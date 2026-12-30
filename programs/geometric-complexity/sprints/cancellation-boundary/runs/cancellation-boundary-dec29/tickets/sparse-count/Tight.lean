import Mathlib.Combinatorics.SetFamily.LYM
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- The extension test only uses finitely many slacks. Equations hold
   automatically on the entire extrapolated line. -/
namespace SparseCount
open Finset

theorem extrapolate {b : ℕ} (x y : Fin b → ℝ)
    (hx : ∀ l, 0 ≤ x l) (hy : ∀ l, 0 ≤ y l)
    (h : ∀ l, x l = 0 → y l = 0) :
    ∃ k : ℝ, 1 < k ∧ ∀ l, 0 ≤ k*x l-y l := by
  let f : Fin b → ℝ := fun l => y l / x l
  have hf : ∀ l, 0 ≤ f l := fun l => div_nonneg (hy l) (hx l)
  have total : 0 ≤ ∑ l, f l := sum_nonneg (fun l _ => hf l)
  refine ⟨2 + ∑ l, f l, by linarith, ?_⟩
  intro l
  by_cases hz : x l = 0
  · simp [hz, h l hz]
  have hpos := lt_of_le_of_ne (hx l) (Ne.symm hz)
  have hle : f l ≤ ∑ i, f i :=
    single_le_sum (f := f) (fun i _ => hf i) (mem_univ l)
  have hy' : y l ≤ (∑ i, f i) * x l := (div_le_iff₀ hpos).mp hle
  linarith

/-- w i j is the value of price i on the chosen lift point for j.
    The last hypothesis is optimality at i applied to the feasible
    extrapolate (k*i-j)/(k-1), after clearing the positive denominator. -/
theorem charge {I : Type} [Fintype I] {b : ℕ}
    (s : I → Fin b → ℝ) (w : I → I → ℝ)
    (pos : ∀ i l, 0 ≤ s i l)
    (sep : ∀ i j, i ≠ j → w i j < w i i)
    (valid : ∀ i j (k : ℝ), 1 < k → (∀ l, 0 ≤ k*s i l-s j l) →
      k*w i i-w i j ≤ (k-1)*w i i) :
    Fintype.card I ≤ b.choose (b/2) := by
  classical
  let code := fun i : I => univ.filter (fun l : Fin b => s i l = 0)
  have reflects : ∀ i j, code i ⊆ code j → i = j := by
    intro i j inc
    by_contra ne
    have hz : ∀ l, s i l = 0 → s j l = 0 := by
      intro l h
      exact (mem_filter.mp (inc (mem_filter.mpr ⟨mem_univ l, h⟩))).2
    obtain ⟨k, hk, ok⟩ := extrapolate _ _ (pos i) (pos j) hz
    linarith only [valid i j k hk ok, sep i j ne]
  have inj : Function.Injective code := by
    intro i j heq
    exact reflects i j (by rw [heq])
  have anti : IsAntichain (· ⊆ ·) (univ.image code).toSet := by
    intro a ha c hc ne sub
    obtain ⟨i, _, rfl⟩ := mem_image.mp ha
    obtain ⟨j, _, rfl⟩ := mem_image.mp hc
    exact ne (congrArg code (reflects i j sub))
  simpa [card_image_of_injective _ inj] using anti.sperner

/-- In the exceptional case every defect is on a bad selector. Then the
    sole selected good selector controls all payload prices. Otherwise
    there is room for the entire possible payload gain. -/
theorem priced (u bad gap p bonus : ℤ)
    (hp : 1 ≤ p) (hbad : bad ≤ gap)
    (hbonus : bonus ≤ p*(u+bad)-p*u*(u-1)+(p-1))
    (exactCase : bad = gap → u = 1 → bonus ≤ p*(1+bad)) :
    bonus-(p+1)*gap ≤ p-gap := by
  by_cases eq : bad = gap ∧ u = 1
  · linarith only [exactCase eq.1 eq.2, congrArg (fun z => p*z) eq.1]
  have loss : 1 ≤ gap-bad+(u-1)^2 := by
    by_cases hu : u = 1
    · have : bad < gap := by omega
      linarith [sq_nonneg (u-1)]
    · have hu' : 1 ≤ (u-1)^2 := by
        rcases lt_or_gt_of_ne hu with h | h
        · have : u ≤ 0 := by omega
          nlinarith
        · have : 2 ≤ u := by omega
          nlinarith
      omega
  have h : 0 ≤ p := by omega
  linarith only [hbonus, mul_le_mul_of_nonneg_left loss h, hp]

theorem falseTie (p s : ℤ) : p*(s-1)+2*p = p*s+p := by ring

#print axioms extrapolate
#print axioms charge
#print axioms priced
#print axioms falseTie
end SparseCount
