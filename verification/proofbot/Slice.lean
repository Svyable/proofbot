/-
Copyright (c) 2026 Sven Hardy Benson. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Sven Hardy Benson
-/
module

/-! Check dependency certificates on the selected rows of a claim ledger.
Row status, evidence and the validity of local implications are external obligations. -/

@[expose] public section

namespace Slice

structure Row where
  key : String
  rank : Nat
  deps : List String

/-- A row must have an earlier witness for every listed dependency. -/
def check (rows : List Row) (roots : List String) : Bool :=
  roots.all (fun k => rows.any (fun r => r.key == k)) &&
    rows.all (fun r => r.deps.all fun k =>
      rows.any fun u => u.key == k && decide (u.rank < r.rank))

theorem check_iff (rows : List Row) (roots : List String) :
    check rows roots = true ↔
      (∀ k ∈ roots, ∃ r ∈ rows, r.key = k) ∧
      ∀ r ∈ rows, ∀ k ∈ r.deps, ∃ u ∈ rows, u.key = k ∧ u.rank < r.rank := by
  simp [check]

/-- No local justification is needed outside the supplied slice. -/
theorem sound {rows : List Row} {roots : List String} (ok : check rows roots = true)
    (claim : String → Prop)
    (step : ∀ r ∈ rows, (∀ k ∈ r.deps, claim k) → claim r.key) :
    ∀ k ∈ roots, claim k := by
  obtain ⟨cover, prior⟩ := (check_iff rows roots).mp ok
  have valid (n : Nat) : ∀ r ∈ rows, r.rank < n → claim r.key := by
    induction n with
    | zero => intro r _ h; omega
    | succ n ih =>
      intro r hr hn
      apply step r hr
      intro k hk
      obtain ⟨u, hu, rfl, lt⟩ := prior r hr k hk
      exact ih u hu (by omega)
  intro k hk
  obtain ⟨r, hr, rfl⟩ := cover k hk
  exact valid _ r hr (Nat.lt_succ_self _)

example : check [⟨"A", 1, ["B"]⟩, ⟨"B", 0, []⟩] ["A"] = true := by decide
example : check [⟨"A", 1, ["B"]⟩] ["A"] = false := by decide
example : check [⟨"A", 1, ["B"]⟩, ⟨"B", 0, ["A"]⟩] ["A"] = false := by decide

end Slice

namespace Slice

/-- Reverse witnesses rule out padding by valid but unused rows. -/
def tight (rows : List Row) (roots : List String) : Bool :=
  rows.all fun r => roots.contains r.key || rows.any fun u =>
    decide (r.rank < u.rank) && u.deps.contains r.key

/-- Every row is forced by roots and downward closure on ranked edges. -/
def least (rows : List Row) (roots : List String) : Prop :=
  ∀ keep : Row → Prop, (∀ r ∈ rows, r.key ∈ roots → keep r) →
    (∀ u ∈ rows, keep u → ∀ r ∈ rows, r.rank < u.rank → r.key ∈ u.deps → keep r) →
    ∀ r ∈ rows, keep r

theorem tight_iff (rows : List Row) (roots : List String) :
    tight rows roots = true ↔ least rows roots := by
  simp only [tight, List.all_eq_true, Bool.or_eq_true, List.contains_iff_mem,
    List.any_eq_true, Bool.and_eq_true, decide_eq_true_eq]
  constructor
  · intro h keep base step
    let bound := (rows.map Row.rank).sum
    have le (r : Row) (hr : r ∈ rows) : r.rank ≤ bound := by
      unfold bound
      clear h base step
      induction rows with
      | nil => contradiction
      | cons a xs ih =>
        rw [List.map_cons, List.sum_cons]
        rcases List.mem_cons.mp hr with eq | mem
        · subst a; omega
        · have := ih mem; omega
    have aux (n : Nat) : ∀ r ∈ rows, bound < r.rank + n → keep r := by
      induction n with
      | zero => intro r hr hn; have := le r hr; omega
      | succ n ih =>
        intro r hr hn
        rcases h r hr with root | ⟨u, hu, lt, dep⟩
        · exact base r hr root
        · exact step u hu (ih u hu (by omega)) r hr lt dep
    exact fun r hr => aux (bound + 1) r hr (by omega)
  · intro h
    exact h (fun r => r.key ∈ roots ∨ ∃ u ∈ rows, r.rank < u.rank ∧ r.key ∈ u.deps)
      (fun _ _ hroot => Or.inl hroot)
      (fun u hu _ _ _ lt dep => Or.inr ⟨u, hu, lt, dep⟩)

example : tight [⟨"root", 1, []⟩, ⟨"padding", 0, []⟩] ["root"] = false := by decide

end Slice

namespace Slice

/-- A live key reachable from an edited row by following uses. -/
inductive Impact (rows : List Row) (edits : List String) : String → Prop
  | seed (r : Row) : r ∈ rows → r.key ∈ edits → Impact rows edits r.key
  | use (r : Row) : r ∈ rows → k ∈ r.deps → Impact rows edits k → Impact rows edits r.key

/-- Check local equations for the proposed rebuild set, including absence of stray keys. -/
def audit (rows : List Row) (edits dirty : List String) : Bool :=
  dirty.all (fun k => rows.any fun r => r.key == k) &&
    rows.all fun r => dirty.contains r.key ==
      (edits.contains r.key || r.deps.any fun k => dirty.contains k)

theorem audit_eq {rows : List Row} {edits dirty : List String}
    (h : audit rows edits dirty = true) :
    (∀ k ∈ dirty, ∃ r ∈ rows, r.key = k) ∧
      ∀ r ∈ rows, (r.key ∈ dirty ↔ r.key ∈ edits ∨ ∃ k ∈ r.deps, k ∈ dirty) := by
  simp [audit] at h
  refine ⟨h.1, fun r hr => ?_⟩
  have eq := congrArg (fun x => x = true) (h.2 r hr)
  simpa using eq

/-- Rank decrease excludes spurious self-supporting marks. -/
theorem exact_impact {rows : List Row} {roots edits dirty : List String}
    (valid : check rows roots = true) (h : audit rows edits dirty = true) (k : String) :
    k ∈ dirty ↔ Impact rows edits k := by
  obtain ⟨live, eq⟩ := audit_eq h
  constructor
  · intro hk
    have aux (n : Nat) : ∀ r ∈ rows, r.rank < n → r.key ∈ dirty → Impact rows edits r.key := by
      induction n with
      | zero => intro r _ hr; omega
      | succ n ih =>
        intro r hr hn hd
        rcases (eq r hr).mp hd with seed | ⟨j, hj, hit⟩
        · exact .seed r hr seed
        · obtain ⟨u, hu, rfl, lt⟩ := ((check_iff _ _).mp valid).2 r hr j hj
          exact .use r hr hj (ih u hu (by omega) hit)
    obtain ⟨r,hr,rfl⟩ := live k hk
    exact aux _ r hr (Nat.lt_succ_self _) hk
  · intro hit
    induction hit with
    | seed r hr he => exact (eq r hr).mpr (.inl he)
    | use r hr hj _ ih => exact (eq r hr).mpr (.inr ⟨_,hj,ih⟩)

/-- For unchanged rows reuse a valid cached fact. Rejustify only dirty rows. -/
theorem rebuild {rows : List Row} {roots edits dirty : List String}
    (hcert : audit rows edits dirty = true) (valid : check rows roots = true)
    (claim : String → Prop) (cached : ∀ r ∈ rows, r.key ∉ edits → (∀ k ∈ r.deps, k ∉ dirty) → claim r.key)
    (redo : ∀ r ∈ rows, r.key ∈ dirty → (∀ k ∈ r.deps, claim k) → claim r.key) :
    ∀ k ∈ roots, claim k := by
  apply sound valid
  intro r hr deps
  by_cases h : r.key ∈ dirty
  · exact redo r hr h deps
  · have eq := (audit_eq hcert).2 r hr
    exact cached r hr (fun he => h (eq.mpr (.inl he)))
      (fun k hk hd => h (eq.mpr (.inr ⟨k,hk,hd⟩)))

end Slice

namespace Slice

/-- Distinct derivations may establish the same key. Cache hits are zero-cost leaves. -/
structure Rule where
  id : String
  row : Row
  cost : Nat

def price (plan : List Rule) := (plan.map Rule.cost).sum

def validPlan (roots : List String) (plan : List Rule) := check (plan.map Rule.row) roots

/-- Enumerate sublists, sharing one selected derivation across all consumers. -/
def options : List Rule → List (List Rule)
  | [] => [[]]
  | r :: rs =>
    let rest := options rs
    rest ++ rest.map (r :: ·)

theorem options_iff (rs plan : List Rule) :
    plan ∈ options rs ↔ plan.Sublist rs := by
  induction rs generalizing plan with
  | nil => simp [options]
  | cons r rs ih =>
    simp only [options, List.mem_append, List.mem_map, ih]
    constructor
    · rintro (h | ⟨p,h,rfl⟩)
      · exact h.cons r
      · exact h.cons_cons r
    · intro h
      cases h with
      | cons _ h => exact .inl h
      | cons_cons _ h => exact .inr ⟨_,h,rfl⟩

def cheapest : List (List Rule) → Option (List Rule)
  | [] => none
  | p :: ps =>
    match cheapest ps with
    | none => some p
    | some q => if price p ≤ price q then some p else some q

theorem cheapest_spec (ps : List (List Rule)) :
    match cheapest ps with
    | none => ps = []
    | some p => p ∈ ps ∧ ∀ q ∈ ps, price p ≤ price q := by
  induction ps with
  | nil => rfl
  | cons p ps ih =>
    rw [cheapest]
    cases h : cheapest ps with
    | none =>
      rw [h] at ih
      change ps = [] at ih
      subst ps
      simp
    | some q =>
      rw [h] at ih
      change q ∈ ps ∧ ∀ t ∈ ps, price q ≤ price t at ih
      dsimp only
      by_cases le : price p ≤ price q
      · rw [ite_eq_left le]
        exact ⟨List.mem_cons_self, fun t ht => by
          rcases List.mem_cons.mp ht with rfl | hmem
          · exact Nat.le_refl _
          · exact Nat.le_trans le (ih.2 t hmem)⟩
      · rw [ite_eq_right le]
        exact ⟨List.mem_cons_of_mem _ ih.1, fun t ht => by
          rcases List.mem_cons.mp ht with rfl | hmem
          · omega
          · exact ih.2 t hmem⟩

def optimize (rs : List Rule) (roots : List String) :=
  cheapest ((options rs).filter (validPlan roots))

theorem optimum (rs : List Rule) (roots : List String) :
    match optimize rs roots with
    | none => ¬ ∃ p, p.Sublist rs ∧ validPlan roots p = true
    | some p => p.Sublist rs ∧ validPlan roots p = true ∧
        ∀ q, q.Sublist rs → validPlan roots q = true → price p ≤ price q := by
  have h := cheapest_spec ((options rs).filter (validPlan roots))
  unfold optimize
  split <;> rename_i e <;> rw [e] at h
  · rintro ⟨p,hp,ok⟩
    have mem := List.mem_filter.mpr ⟨(options_iff rs p).mpr hp,ok⟩
    rw [show (options rs).filter (validPlan roots) = [] from h] at mem
    contradiction
  · obtain ⟨mem,best⟩ := h
    obtain ⟨sub,ok⟩ := List.mem_filter.mp mem
    exact ⟨(options_iff _ _).mp sub,ok,fun q hq hv =>
      best q (List.mem_filter.mpr ⟨(options_iff _ _).mpr hq,hv⟩)⟩

end Slice

namespace Slice

/-- Only the selected derivations need local justifications, even for shared keys. -/
theorem optimize_sound {rs roots p} (h : optimize rs roots = some p)
    (claim : String → Prop)
    (step : ∀ r ∈ p, (∀ k ∈ r.row.deps, claim k) → claim r.row.key) :
    ∀ k ∈ roots, claim k := by
  have best := optimum rs roots
  rw [h] at best
  apply sound best.2.1
  intro row hr
  obtain ⟨r,mem,rfl⟩ := List.mem_map.mp hr
  exact step r mem

end Slice

namespace Slice

def needed (roots : List String) (chosen : List Rule) :=
  roots ++ chosen.flatMap (fun r => r.row.deps)

/-- Each uncovered obligation must have a supplier within the residual budget.
This takes a maximum of individual lower bounds, so sharing is never charged twice. -/
def possible (roots : List String) (cap : Nat) (chosen rest : List Rule) : Bool :=
  decide (price chosen < cap) && (needed roots chosen).all fun k =>
    chosen.any (fun r => r.row.key == k) ||
    rest.any (fun r => r.row.key == k && decide (price chosen + r.cost < cap))

theorem member_cost {r : Rule} {rs : List Rule} (hr : r ∈ rs) : r.cost ≤ price rs := by
  induction rs with
  | nil => contradiction
  | cons x xs ih =>
    have eq : price (x::xs) = x.cost + price xs := by simp [price]
    rw [eq]
    rcases List.mem_cons.mp hr with rfl | h
    · omega
    · have := ih h; omega

theorem possible_of_plan {roots cap chosen rest tail} (sub : List.Sublist tail rest)
    (ok : validPlan roots (chosen ++ tail) = true) (lt : price (chosen ++ tail) < cap) :
    possible roots cap chosen rest = true := by
  have eq : price (chosen ++ tail) = price chosen + price tail := by simp [price]
  obtain ⟨base,step⟩ := (check_iff _ _).mp ok
  simp only [possible, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true,
    Bool.or_eq_true, List.any_eq_true, beq_iff_eq]
  refine ⟨by omega, ?_⟩
  intro k hk
  have key : ∃ u ∈ (chosen ++ tail).map Rule.row, u.key = k := by
    rcases List.mem_append.mp hk with root | dep
    · exact base k root
    · obtain ⟨r,hr,hk'⟩ := List.mem_flatMap.mp dep
      obtain ⟨u,hu,he,_⟩ := step r.row
        (List.mem_map_of_mem (List.mem_append_left tail hr)) k hk'
      exact ⟨u,hu,he⟩
  obtain ⟨u,hu,he⟩ := key
  obtain ⟨r,hr,rfl⟩ := List.mem_map.mp hu
  rcases List.mem_append.mp hr with old | new
  · exact .inl ⟨r,old,he⟩
  · have := member_cost new
    exact .inr ⟨r,sub.subset new,he,by omega⟩

/-- Strict improvement oracle with an incumbent price. -/
def beats (roots : List String) (cap : Nat) : List Rule → List Rule → Bool
  | chosen, [] => decide (price chosen < cap) && validPlan roots chosen
  | chosen, r::rs => possible roots cap chosen (r::rs) &&
    (beats roots cap chosen rs || beats roots cap (chosen ++ [r]) rs)

theorem beats_iff (roots : List String) (cap : Nat) (chosen rs : List Rule) :
    beats roots cap chosen rs = true ↔ ∃ t, t.Sublist rs ∧
      validPlan roots (chosen ++ t) = true ∧ price (chosen ++ t) < cap := by
  induction rs generalizing chosen with
  | nil => simp [beats, and_comm]
  | cons r rs ih =>
    rw [beats,Bool.and_eq_true,Bool.or_eq_true,ih,ih]
    constructor
    · rintro ⟨_, (⟨t,h,ok,lt⟩ | ⟨t,h,ok,lt⟩)⟩
      · exact ⟨t,h.cons r,ok,lt⟩
      · exact ⟨r::t,h.cons_cons r,by simpa using ok,by simpa using lt⟩
    · rintro ⟨t,h,ok,lt⟩
      refine ⟨possible_of_plan h ok lt, ?_⟩
      cases h with
      | cons _ h => exact .inl ⟨_,h,ok,lt⟩
      | cons_cons _ h => exact .inr ⟨_,h,by simpa using ok,by simpa using lt⟩

theorem no_better {roots rs p} (h : beats roots (price p) [] rs = false) :
    ∀ t, t.Sublist rs → validPlan roots t = true → price p ≤ price t := by
  intro t sub ok
  apply Nat.le_of_not_lt
  intro lt
  have := (beats_iff roots (price p) [] rs).mpr ⟨t,sub,ok,lt⟩
  simp [h] at this

end Slice

namespace Slice

theorem price_sublist {p rs : List Rule} (sub : p.Sublist rs) : price p ≤ price rs := by
  induction sub with
  | slnil => exact Nat.le_refl _
  | cons x _ ih =>
    simp only [price,List.map_cons,List.sum_cons] at *
    omega
  | cons_cons x _ ih =>
    simp only [price,List.map_cons,List.sum_cons] at *
    omega

/-- A strict cap above the whole menu cannot exclude a possible derivation. -/
theorem exhausted_iff (roots : List String) (rs : List Rule) :
    beats roots (price rs + 1) [] rs = false ↔ ¬ ∃ t, t.Sublist rs ∧ validPlan roots t = true := by
  rw [Bool.eq_false_iff, ne_eq, beats_iff]
  constructor
  · rintro h ⟨t,sub,ok⟩
    exact h ⟨t,sub,ok,Nat.lt_succ_of_le (price_sublist sub)⟩
  · rintro h ⟨t,sub,ok,_⟩
    exact h ⟨t,sub,ok⟩

end Slice

namespace Slice

/-- Only old, unaffected facts are available for free. Unknown keys remain obligations. -/
def reuse (old : List Row) (dirty : List String) (k : String) :=
  old.any (fun r => r.key == k) && !dirty.contains k

theorem reuse_iff {old roots edits dirty} (valid : check old roots = true)
    (ok : audit old edits dirty = true) (k : String) :
    reuse old dirty k = true ↔ (∃ r ∈ old, r.key = k) ∧ ¬ Impact old edits k := by
  simp [reuse, ← exact_impact valid ok]

def residual (cached : String → Bool) (ks : List String) := ks.filter fun k => !cached k

def reduceRule (cached : String → Bool) (r : Rule) : Rule :=
  {r with row := {r.row with deps := residual cached r.row.deps}}

theorem repair_price (cached : String → Bool) (p : List Rule) :
    price (p.map (reduceRule cached)) = price p := by
  simp [price,List.map_map,Function.comp_def,reduceRule]

/-- A selected residual plan needs evidence for cache hits and for its original rules. -/
theorem repair_sound {cached roots} {p : List Rule}
    (ok : validPlan (residual cached roots) (p.map (reduceRule cached)) = true)
    (claim : String → Prop) (hit : ∀ k, cached k = true → claim k)
    (step : ∀ r ∈ p, (∀ k ∈ r.row.deps, claim k) → claim r.row.key) :
    ∀ k ∈ roots, claim k := by
  have resolve (ks : List String) (h : ∀ k ∈ residual cached ks, claim k) :
      ∀ k ∈ ks, claim k := by
    intro k hk
    cases e : cached k with
    | true => exact hit k e
    | false => exact h k (List.mem_filter.mpr ⟨hk,by simp [e]⟩)
  apply resolve
  apply sound ok
  intro u hu
  obtain ⟨r,hr,rfl⟩ := List.mem_map.mp hu
  obtain ⟨v,hv,rfl⟩ := List.mem_map.mp hr
  exact fun deps => step v hv (resolve _ deps)

/-- Pruning cached premises preserves the exact improvement problem on original rule IDs. -/
theorem repair_iff (cached : String → Bool) (roots : List String) (rs : List Rule) (cap : Nat) :
    beats (residual cached roots) cap [] (rs.map (reduceRule cached)) = true ↔
      ∃ p, p.Sublist rs ∧ validPlan (residual cached roots) (p.map (reduceRule cached)) = true ∧
        price p < cap := by
  rw [beats_iff]
  constructor
  · rintro ⟨t,sub,ok,lt⟩
    obtain ⟨p,hp,rfl⟩ := List.sublist_map_iff.mp sub
    exact ⟨p,hp,ok,by simpa [repair_price] using lt⟩
  · rintro ⟨p,hp,ok,lt⟩
    exact ⟨_,hp.map _,ok,by simpa [repair_price] using lt⟩

end Slice
