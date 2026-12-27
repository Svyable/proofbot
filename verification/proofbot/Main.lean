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

def main : IO UInt32 := do
  let data ← (← IO.getStdin).getLine
  let .ok (q : Input) := Json.parse data >>= fromJson? | return 2
  let keys := q.rows.map Entry.key
  if keys.eraseDups.length != keys.length then return 2
  let rows := (q.rows.map fun r => ⟨r.key, r.rank, r.deps⟩)
  let ok := Slice.check rows q.roots && Slice.tight rows q.roots &&
    Slice.audit rows (q.edits?.getD []) (q.dirty?.getD [])
  IO.println (if ok then "PASS" else "FAIL")
  return if ok then 0 else 1
