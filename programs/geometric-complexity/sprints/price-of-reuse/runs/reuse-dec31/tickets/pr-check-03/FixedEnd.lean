import Mathlib.Data.Matrix.Rank
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
open Finset

/-! Consequences of testing one fixed negative column by singleton payload differences. -/
namespace FixedEnd

/-- Two component slacks are dominated by N times their common average.
The quotient at a zero average is harmless even for a nonzero multiplier. -/
theorem component {lam N z x y : ℝ} (hl : 0 < lam) (hn : 0 ≤ N) (hz : 0 ≤ z)
    (hx : 0 ≤ x) (hy : 0 ≤ y) (ux : x ≤ N * z) (uy : y ≤ N * z) (b : ℝ) :
    |(x - y) / (lam * z)| ≤ N / lam ∧
    (x - y) / (lam * z) * (b * z) = b * (x - y) / lam := by
  rcases hz.eq_or_lt with e | h
  · subst z
    rw [mul_zero] at ux uy
    rw [le_antisymm ux hx, le_antisymm uy hy]
    simpa using div_nonneg hn hl.le
  constructor
  · rw [abs_div, abs_of_pos (mul_pos hl h), div_le_div_iff₀ (mul_pos hl h) hl]
    have hxy : |x - y| ≤ N * z := abs_le.mpr ⟨by linarith, by linarith⟩
    calc
      _ ≤ N * z * lam := mul_le_mul_of_nonneg_right hxy hl.le
      _ = _ := by ring
  · field_simp
    ring

variable {L I J : Type*} [Fintype L] {k : ℕ}

/-- Every combination on at most k physical rows misses some data bit by
more than η. The functions U depend on the end, not the starting step. -/
def Far (U : J → I → L → ℝ) (δ : I → ℝ) (k : ℕ) (η : ℝ) : Prop :=
  ∀ (j : J) (D : Finset L), D.card ≤ k → ∀ f : L → ℝ, (∀ l ∉ D, f l = 0) →
    ∃ i, η < |δ i - ∑ l, U j i l * f l|

variable {U : J → I → L → ℝ} {δ : I → ℝ} {Y : J → L → ℝ}

/-- Even with tiny nonzero payments, the unit entries cannot fit on k rows. -/
theorem many {B : ℝ} (hb : 0 ≤ B)
    (far : Far U δ k (Fintype.card L * B))
    (bound : ∀ j i l, |U j i l| ≤ B) (pos : ∀ j l, 0 ≤ Y j l)
    (read : ∀ j i, (∑ l, U j i l * Y j l) = δ i) (j : J) :
    k < (univ.filter fun l => 1 ≤ Y j l).card := by
  classical
  let D := univ.filter (fun l => 1 ≤ Y j l)
  let f (l : L) := if l ∈ D then Y j l else 0
  by_contra! small
  obtain ⟨i, hi⟩ := far j D small f (by intro l hl; simp [f, hl])
  apply not_le.mpr hi
  rw [← read j i, ← sum_sub_distrib]
  refine (abs_sum_le_sum_abs _ _).trans ?_
  have each (l : L) : |U j i l * Y j l - U j i l * f l| ≤ B := by
    by_cases h : l ∈ D
    · simpa [f, h] using hb
    have y : Y j l ≤ 1 := le_of_not_ge (fun p => h (mem_filter.mpr ⟨mem_univ _, p⟩))
    simp only [f, if_neg h, mul_zero, sub_zero, abs_mul, abs_of_nonneg (pos j l)]
    exact (mul_le_of_le_one_right (abs_nonneg _) y).trans (bound j i l)
  simpa using (sum_le_sum (s := univ) (fun l _ => each l))

variable [Fintype J] [LinearOrder J]

/-- Delete the physical rows D, then keep arbitrary nonzero scalings of the
original columns. J may be any selected ordered subset of the payload steps. -/
theorem independent {η : ℝ} (hη : 0 ≤ η) (far : Far U δ k η)
    (read : ∀ j i, (∑ l, U j i l * Y j l) = δ i)
    (prior : ∀ j p, p < j → ∀ i, (∑ l, U j i l * Y p l) = 0)
    (D : Finset L) (hk : D.card ≤ k) (c : J → ℝ) (hc : ∀ j, c j ≠ 0) :
    LinearIndependent ℝ (fun j : J => fun l : {l : L // l ∉ D} => c j * Y j l) := by
  classical
  rw [Fintype.linearIndependent_iff]
  intro g hg j
  by_contra hj
  let S := univ.filter fun p => g p ≠ 0
  have hs : S.Nonempty := ⟨j, mem_filter.mpr ⟨mem_univ _, hj⟩⟩
  let q := S.max' hs
  have gq : g q ≠ 0 := (mem_filter.mp (S.max'_mem hs)).2
  let u (l : L) := ∑ p, g p * (c p * Y p l)
  have zero (l : L) (hl : l ∉ D) : u l = 0 := by
    have t := congrFun hg (⟨l, hl⟩ : {l : L // l ∉ D})
    rw [sum_apply] at t
    exact t
  let f (l : L) := (g q * c q)⁻¹ * u l
  obtain ⟨i, hi⟩ := far q D hk f (fun l hl => by simp [f, zero l hl])
  have col (p : J) :
      (∑ l, U q i l * (g p * (c p * Y p l))) =
      g p * c p * ∑ l, U q i l * Y p l := by
    rw [mul_sum]
    exact sum_congr rfl fun l _ => by ring
  have main : (∑ l, U q i l * u l) = g q * c q * δ i := by
    unfold u
    simp_rw [mul_sum]
    rw [sum_comm]
    simp_rw [col]
    rw [sum_eq_single q, read]
    · intro p _ hne
      by_cases hp : g p = 0
      · simp [hp]
      have ple : p ≤ q := S.le_max' p (mem_filter.mpr ⟨mem_univ _, hp⟩)
      rw [prior q p (lt_of_le_of_ne ple hne) i, mul_zero]
    · simp
  have exactly : (∑ l, U q i l * f l) = δ i := by
    calc
      _ = (g q * c q)⁻¹ * ∑ l, U q i l * u l := by
        rw [mul_sum]
        exact sum_congr rfl fun l _ => by unfold f; ring
      _ = _ := by rw [main, inv_mul_cancel_left₀ (mul_ne_zero gq (hc q))]
  rw [exactly, sub_self, abs_zero] at hi
  exact (not_lt.mpr hη) hi

#print axioms component
#print axioms many
#print axioms independent
end FixedEnd
