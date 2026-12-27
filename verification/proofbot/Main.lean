import Lean.Data.Json
import Slice

open Lean

structure Entry where
  key : String
  rank : Nat
  deps : List String
  deriving FromJson

structure Input where
  roots : List String
  rows : List Entry
  edits? : Option (List String)
  dirty? : Option (List String)
  deriving FromJson

structure ProofRule where
  key : String
  rank : Nat
  deps : List String
  id : String
  cost : Nat
  deriving FromJson

structure Query where
  roots : List String
  rules : List ProofRule
  deriving FromJson

def cheapestPlan (data : String) : IO UInt32 := do
  let .ok (q : Query) := Json.parse data >>= fromJson? | return 2
  let ids := q.rules.map ProofRule.id
  if ids.length > 14 || ids.eraseDups.length != ids.length then return 2
  let rs := q.rules.map fun r => Slice.Rule.mk r.id ⟨r.key,r.rank,r.deps⟩ r.cost
  let some p := Slice.optimize rs q.roots | IO.println "UNSAT"; return 1
  IO.println (toJson (Slice.price p, p.map Slice.Rule.id)).compress
  return 0

structure Incumbent where
  roots : List String
  rules : List ProofRule
  selected : List String
  history? : Option Input
  deriving FromJson

def certifyPrice (data : String) : IO UInt32 := do
  let .ok (q : Incumbent) := Json.parse data >>= fromJson? | return 2
  let ids := q.rules.map ProofRule.id
  if ids.eraseDups.length != ids.length then return 2
  let rs := q.rules.map fun r => Slice.Rule.mk r.id ⟨r.key,r.rank,r.deps⟩ r.cost
  let mut cached : String → Bool := fun _ => false
  if let some prev := q.history? then
    let keys := prev.rows.map Entry.key
    if keys.eraseDups.length != keys.length then return 2
    let old := prev.rows.map fun r => Slice.Row.mk r.key r.rank r.deps
    let dirty := prev.dirty?.getD []
    if !(Slice.check old prev.roots && Slice.tight old prev.roots &&
        Slice.audit old (prev.edits?.getD []) dirty) then return 1
    cached := Slice.reuse old dirty
  let roots := Slice.residual cached q.roots
  let rs := rs.map (Slice.reduceRule cached)
  if q.selected.isEmpty && !roots.isEmpty then
    if Slice.beats roots (Slice.price rs + 1) [] rs then return 1
    IO.println "UNSAT"
    return 0
  let p := rs.filter fun r => q.selected.contains r.id
  if p.map Slice.Rule.id != q.selected then return 2
  if !Slice.validPlan roots p || Slice.beats roots (Slice.price p) [] rs then return 1
  IO.println (Slice.price p)
  return 0

def main (args : List String) : IO UInt32 := do
  let data ← (← IO.getStdin).getLine
  if args == ["bound"] then return ← certifyPrice data
  if args == ["optimize"] then return ← cheapestPlan data
  if !args.isEmpty then return 2
  let .ok (q : Input) := Json.parse data >>= fromJson? | return 2
  let keys := q.rows.map Entry.key
  if keys.eraseDups.length != keys.length then return 2
  let rows := (q.rows.map fun r => ⟨r.key, r.rank, r.deps⟩)
  let ok := Slice.check rows q.roots && Slice.tight rows q.roots &&
    Slice.audit rows (q.edits?.getD []) (q.dirty?.getD [])
  IO.println (if ok then "PASS" else "FAIL")
  return if ok then 0 else 1
