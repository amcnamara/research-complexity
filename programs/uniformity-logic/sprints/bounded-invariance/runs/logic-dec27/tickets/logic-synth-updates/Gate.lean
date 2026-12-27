import Std

namespace Gate

-- Enabled answers assert only that the particular word is good.
variable {E X : Type}

def certificate (enabled error : E → X → Prop) (e : E) (x : X) :=
  enabled e x ∧ ¬ error e x

theorem dichotomy (enabled error : E → X → Prop)
    (paid : ∀ e x, ¬ enabled e x → ∃ y, error e y) (e : E) :
    (∀ x, certificate enabled error e x) ↔ (∀ x, ¬ error e x) := by
  constructor
  · intro all x
    exact (all x).2
  · intro clean x
    refine ⟨?_, clean x⟩
    by_cases h : enabled e x
    · exact h
    · obtain ⟨y, hy⟩ := paid e x h
      exact False.elim (clean y hy)

-- The recorded yes need only survive on enabled words named by the run.
theorem preserve (enabled base final : E → X → Prop) (seen : E → X → Prop)
    (robust : ∀ e x, seen e x → enabled e x → ¬ base e x)
    (miss : ∀ e x, seen e x → enabled e x → ¬ final e x) :
    ∀ e x, seen e x →
      (certificate enabled base e x ↔ certificate enabled final e x) := by
  intro e x hx
  exact ⟨fun h => ⟨h.1, miss e x hx h.1⟩, fun h => ⟨h.1, robust e x hx h.1⟩⟩

-- Count as in logic-proof-cubic/Cover.lean, specialized to probe sets.
-- A common planting avoids all exceptional sets on a selected path.
-- A list may repeat a probe; its length is an upper bound.
theorem unionCost (labels : List X) (probes : List E) (hit : E → X → Bool)
    (K : Nat) (cost : ∀ e ∈ probes, K * labels.countP (hit e) ≤ labels.length) :
    K * labels.countP (fun x => probes.any (fun e => hit e x)) ≤
      probes.length * labels.length := by
  induction probes with
  | nil => simp
  | cons e es ih =>
    have a := cost e (by simp)
    have b := ih (fun f hf => cost f (by simp [hf]))
    have sub : labels.countP (fun x => (e::es).any (fun f => hit f x)) ≤
        labels.countP (fun x => es.any (fun f => hit f x)) + labels.countP (hit e) := by
      clear a b ih cost
      induction labels with
      | nil => simp
      | cons x xs ih =>
        simp only [List.countP_cons, List.any_cons] at ih ⊢
        cases u : hit e x <;> cases v : es.any (fun f => hit f x) <;>
          simp [u, v] <;> omega
    have f := Nat.mul_le_mul_left K sub
    rw [Nat.mul_add] at f
    rw [List.length_cons, Nat.succ_mul]
    omega

theorem surviving (labels : List X) (probes : List E) (hit : E → X → Bool)
    (K : Nat) (many : 0 < labels.length) (few : probes.length < K)
    (cost : ∀ e ∈ probes, K * labels.countP (hit e) ≤ labels.length) :
    ∃ x ∈ labels, ∀ e ∈ probes, hit e x = false := by
  have bound := unionCost labels probes hit K cost
  have smaller := Nat.mul_lt_mul_of_pos_right few many
  have neq : labels.countP (fun x => probes.any (fun e => hit e x)) ≠ labels.length := by
    intro h
    rw [h] at bound
    omega
  clear bound smaller many cost
  induction labels with
  | nil => exact False.elim (neq rfl)
  | cons x xs ih =>
    by_cases he : probes.any (fun e => hit e x)
    · rw [List.countP_cons, he, List.length_cons] at neq
      obtain ⟨z, hz, h⟩ := ih (by intro ht; apply neq; simp [ht])
      exact ⟨z, .tail _ hz, h⟩
    · refine ⟨x, by simp, ?_⟩
      intro e hem
      cases hy : hit e x with
      | false => rfl
      | true => exact False.elim (he (List.any_eq_true.mpr ⟨e, hem, hy⟩))

#print axioms dichotomy
#print axioms preserve
#print axioms surviving
end Gate
