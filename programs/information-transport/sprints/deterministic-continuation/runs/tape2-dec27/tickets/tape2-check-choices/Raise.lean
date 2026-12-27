import Loss

/-! The cost in the pinned shared-circuit model cannot jump over a target
along any path of coordinate substitutions with at most one new gate each.
The caller states what values must remain fixed at the intermediate steps. -/
namespace ChoiceCheck

open LateBlock

variable {α : Type} {P : Wire α → Prop} {xs base : List (Wire α)}
  {φ : α → α} {f : Wire α} {n : Nat}

private theorem liftHas (input : ∀ a, P a → Has P base (a ∘ φ))
    (h : Has P xs f) : Has P (xs.map (· ∘ φ) ++ base) (f ∘ φ) := by
  rcases h with ⟨i,rfl⟩ | hp | hm
  · exact .inl ⟨i,rfl⟩
  · rcases input f hp with hc | hq | hq
    · exact .inl hc
    · exact .inr (.inl hq)
    · exact .inr (.inr (List.mem_append_right _ hq))
  · exact .inr (.inr (List.mem_append_left _ (List.mem_map_of_mem hm)))

private theorem liftTrace (start : Trace P base)
    (input : ∀ a, P a → Has P base (a ∘ φ)) (h : Trace P xs) :
    Trace P (xs.map (· ∘ φ) ++ base) := by
  induction h with
  | nil => exact start
  | @add ys a b op _ ha hb unary ih =>
    have commute : gate op a b ∘ φ = gate op (a ∘ φ) (b ∘ φ) := by
      cases op <;> rfl
    rw [List.map_cons, List.cons_append, commute]
    exact Trace.add ih (liftHas input ha) (liftHas input hb)
      (fun inv => by rw [unary inv])

/-- All transformed primary signals are available simultaneously from a
single optional gate. It can feed arbitrarily many pins and the output. -/
def OneStep (P : Wire α → Prop) (φ : α → α) : Prop :=
  ∃ base, Trace P base ∧ base.length ≤ 1 ∧ ∀ a, P a → Has P base (a ∘ φ)

theorem substitute (step : OneStep P φ) (h : Realizes P f n) :
    ∃ m, Realizes P (f ∘ φ) m ∧ m ≤ n + 1 := by
  obtain ⟨init, start, small, input⟩ := step
  obtain ⟨ys, ok, output, rfl⟩ := h
  exact ⟨_, ⟨_, liftTrace start input ok, liftHas input output, rfl⟩,
    by rw [List.length_append, List.length_map]; omega⟩

inductive Chain (P safe : Wire α → Prop) : Wire α → Wire α → Prop where
  | stop {u : Wire α} (ok : safe u) : Chain P safe u u
  | next {u : Wire α} {τ : α → α} {g : Wire α} (ok : safe u) (step : OneStep P τ)
      (rest : Chain P safe (u ∘ τ) g) : Chain P safe u g

/-- There is an exact-cost protected intermediate even if costs drop on
some steps. No procedure for finding a minimizing circuit is assumed. -/
theorem exactCore {safe : Wire α → Prop} {g : Wire α} {c : Nat}
    (steps : Chain P safe f g) (cheap : Realizes P f n) (le : n ≤ c)
    (expensive : Lower P g (c + 1)) :
    ∃ a, safe a ∧ Realizes P a c ∧ Lower P a c := by
  induction steps generalizing n with
  | stop _ =>
    have := expensive n cheap
    omega
  | @next f φ g ok step _ ih =>
    by_cases bound : Lower P f c
    · have := bound n cheap
      have eq : n = c := by omega
      exact ⟨f, ok, eq ▸ cheap, bound⟩
    · unfold Lower at bound
      obtain ⟨j, absent⟩ := Classical.not_forall.mp bound
      have cost : Realizes P f j := Classical.byContradiction
        (fun no => absent (fun existsJ => False.elim (no existsJ)))
      have lt : j < c := Nat.lt_of_not_ge (fun ge => absent (fun _ => ge))
      obtain ⟨m, built, size⟩ := substitute step cost
      exact ih built (by omega) expensive

#print axioms substitute
#print axioms exactCore
end ChoiceCheck
