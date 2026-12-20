import Mathlib.Data.Real.Archimedean
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace BornTV

/-- If every internal node has all child ranks at least its own,
    some node has all its children at its own rank. The root depth
    is zero and we have W levels of cuts. -/
theorem children {K W : ℕ} (r : List (Fin K) → ℕ)
    (bounds : ∀ s, s.length ≤ W → 1 ≤ r s ∧ r s ≤ W)
    (mono : ∀ s i, s.length < W → r s ≤ r (i :: s)) :
    ∃ s, s.length < W ∧ ∀ i, r s = r (i :: s) := by
  by_contra! bad
  have step : ∀ n ≤ W, ∃ s, s.length = n ∧ n < r s := by
    intro n
    induction n with
    | zero =>
      intro _
      exact ⟨[], rfl, (bounds [] (Nat.zero_le W)).1⟩
    | succ n ih =>
      intro hn
      obtain ⟨s, hs, h⟩ := ih (by omega)
      have lt : s.length < W := by omega
      obtain ⟨i, hi⟩ := bad s lt
      have inc := mono s i lt
      exact ⟨i :: s, by simp [hs], by omega⟩
  obtain ⟨s, hs, h⟩ := step W le_rfl
  exact (not_le_of_gt h) (bounds s hs.le).2

/-- Dimensions of consecutive nonzero projector spans cannot grow
    strictly for W² consecutive steps. -/
theorem plateau (d : ℕ → ℕ) (m : ℕ)
    (bounds : ∀ i ≤ m, 1 ≤ d i ∧ d i ≤ m)
    (mono : ∀ i < m, d i ≤ d (i+1)) :
    ∃ i < m, d i = d (i+1) := by
  by_contra! bad
  have step : ∀ n ≤ m, n < d n := by
    intro n
    induction n with
    | zero => exact fun _ => (bounds 0 (Nat.zero_le m)).1
    | succ n ih =>
      intro hn
      have h := ih (by omega)
      have h1 := mono n hn
      have h2 := bad n hn
      omega
  exact (not_le_of_gt (step m le_rfl)) (bounds m le_rfl).2

/-- Passing the readout identities from reachable projectors to
    their real linear span. -/
theorem extend {E : Type*} [AddCommGroup E] [Module ℝ E]
    {s : Set E} (hs : Submodule.span ℝ s = ⊤)
    (a b : E →ₗ[ℝ] ℝ) (agree : ∀ x ∈ s, a x = b x) :
    ∀ x, a x = b x := by
  have sub : Submodule.span ℝ s ≤ LinearMap.ker (a - b) := by
    apply Submodule.span_le.mpr
    intro x hx
    exact LinearMap.mem_ker.mpr (sub_eq_zero.mpr (agree x hx))
  rw [hs] at sub
  intro x
  exact sub_eq_zero.mp (LinearMap.mem_ker.mp (sub (Submodule.mem_top : x ∈ ⊤)))

/-- At a plateau take E,V' to be the earlier and later real spans.
    T₀ and T₁ are the two restricted congruences. The hypothesis on
    good is positivity after applying one inverse then the other map,
    not reachability. -/
theorem impossible {E V : Type*} (T₀ T₁ : E ≃ V) (good : V → Prop)
    (L H : V → ℝ)
    (pres : ∀ x, good (T₁ x) → good (T₀ x))
    (obs : ∀ x, good x → H x ≤ L x)
    (same : ∀ x, L (T₀ x) = L (T₁ x))
    (double : ∀ x, H (T₀ x) = 2 * H (T₁ x))
    (z : V) (az : good z) (hz : 0 < H z) : False := by
  have iterate : ∀ j : ℕ, ∃ v, good v ∧ L v = L z ∧ H v = 2 ^ j * H z := by
    intro j
    induction j with
    | zero => exact ⟨z, az, rfl, by simp⟩
    | succ j ih =>
      obtain ⟨v, av, lv, hv⟩ := ih
      refine ⟨T₀ (T₁.symm v), pres _ (by simpa using av), ?_, ?_⟩
      · rw [same, Equiv.apply_symm_apply, lv]
      · rw [double, Equiv.apply_symm_apply, hv, pow_succ]
        ring
  obtain ⟨j, hj⟩ := pow_unbounded_of_one_lt (L z / H z) (show (1:ℝ) < 2 by norm_num)
  obtain ⟨v, av, lv, hv⟩ := iterate j
  have bound := obs v av
  rw [lv, hv] at bound
  exact (not_le_of_gt ((div_lt_iff₀ hz).mp hj)) bound

#print axioms children
#print axioms plateau
#print axioms extend
#print axioms impossible

end BornTV
