import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DenseCover

/-- One fixed term of a decomposition suffices at all the contacts,
    by applying this lemma to the deficits of each law in turn. -/
theorem fixed_term {ι : Type} [Fintype ι] (a f : ι → ℝ)
    (ha : ∀ i, 0 ≤ a i) (hf : ∀ i, 0 ≤ f i)
    (zero : ∑ i, a i * f i = 0) (j : ι) (hj : 0 < a j) : f j = 0 := by
  have h : a j * f j ≤ ∑ i, a i * f i :=
    Finset.single_le_sum (fun i _ => mul_nonneg (ha i) (hf i)) (Finset.mem_univ j)
  exact le_antisymm (le_of_mul_le_mul_left (by rw [mul_zero]; linarith) hj) (hf j)

theorem flip (a y : ℝ) (ha : 0 < a) (hf : -a*y ≤ a*y) : 0 ≤ y := by
  exact le_of_mul_le_mul_left (by linarith : a*0 ≤ a*y) ha

theorem swap (a b y z : ℝ) (hl : b < a)
    (h : b*y + a*z ≤ a*y + b*z) : z ≤ y := by
  exact le_of_mul_le_mul_left (by linarith : (a-b)*z ≤ (a-b)*y) (sub_pos.mpr hl)

/-- A common order leaves no incomparable support sets, even near zero. -/
theorem nested {ι : Type} (level u v : ι → ℝ) (hu : ∀ i, 0 ≤ u i)
    (hv : ∀ i, 0 ≤ v i) (ou : ∀ i j, level i ≤ level j → u i ≤ u j)
    (ov : ∀ i j, level i ≤ level j → v i ≤ v j) :
    (∀ i, u i ≠ 0 → v i ≠ 0) ∨ (∀ i, v i ≠ 0 → u i ≠ 0) := by
  by_contra! h
  obtain ⟨⟨i, hi, hvi⟩, ⟨j, hj, huj⟩⟩ := h
  rcases le_total (level i) (level j) with e|e
  · exact hi (le_antisymm (by linarith [ou i j e]) (hu i))
  · exact hj (le_antisymm (by linarith [ov j i e]) (hv j))

theorem lift_inclusion {ι κ : Type} (f g : ι → ℝ) (key : ι → κ)
    (h : ∀ i, f i ≠ 0 → g i ≠ 0) (k : κ)
    (hk : ∃ i, key i = k ∧ f i ≠ 0) : ∃ j, key j = k ∧ g j ≠ 0 := by
  obtain ⟨i, hi, hv⟩ := hk
  exact ⟨i, hi, h i hv⟩

/- The two edges at a matched endpoint and its mate cancel in a
   signed group average, irrespective of the third label's sign. -/
theorem cancel (a b w : ℝ) : a*b*w + (-a)*b*w = 0 := by ring

theorem signed_average {ι : Type} [Fintype ι]
    (a r : ι → ℝ) (x E : ℝ) (ha : ∀ i, 0 ≤ a i)
    (one : ∑ i, a i = 1) (err : ∀ i, |x-r i| ≤ E) :
    |x - ∑ i, a i * r i| ≤ E := by
  have bounds : ∀ i, a i * (x-E) ≤ a i * r i ∧ a i * r i ≤ a i * (x+E) := by
    intro i
    have h := abs_le.mp (err i)
    constructor <;> apply mul_le_mul_of_nonneg_left _ (ha i) <;> linarith
  have lo := Finset.sum_le_sum (s := Finset.univ) (fun i _ => (bounds i).1)
  have hi := Finset.sum_le_sum (s := Finset.univ) (fun i _ => (bounds i).2)
  rw [← Finset.sum_mul, one] at lo hi
  rw [abs_le]
  constructor <;> linarith

theorem odd_walk (x E : ℝ) (h : |x-(-x)| ≤ E) : |x| ≤ E := by
  rw [abs_le] at h ⊢
  constructor <;> linarith

theorem query_error (N ρ k p r r' s s' : ℝ) (hn : 2 ≤ N) (hm : 0 ≤ ρ)
    (hq : |k-r-s| ≤ 2*N*ρ) (hr : |r-r'| ≤ ρ) (hs : |s-s'| ≤ ρ)
    (hk : p = r'+s') : |k-p| ≤ 3*N*ρ := by
  rw [abs_le] at hq hr hs ⊢
  constructor <;> nlinarith

theorem adjacency (N ρ a b c d e : ℝ) (hn : 2 ≤ N) (hm : 0 ≤ ρ)
    (hs : |a-b| ≤ 32*N^3*ρ) (hchain : |b-c| ≤ N*(32*N^3*ρ))
    (hq : |c-d| ≤ 32*N^3*ρ) (hu : |d+e| ≤ ρ) : |a+e| ≤ 128*N^4*ρ := by
  have h₁ : 0 ≤ N := by linarith
  have h₂ : 0 ≤ N^3 * ρ := mul_nonneg (pow_nonneg h₁ 3) hm
  have h₃ : N^3 * ρ ≤ N^4 * ρ := by
    linarith [mul_le_mul_of_nonneg_right (show 1 ≤ N by linarith) h₂]
  have h₄ : ρ ≤ N^4 * ρ :=
    le_mul_of_one_le_left hm (one_le_pow₀ (by linarith))
  rw [abs_le] at hs hchain hq hu ⊢
  constructor <;> linarith

/-- Multiply by N^4 to compare the center improvement to the
    contribution of all three repaired entries. -/
theorem repair_gain (N η ρ a b c center : ℝ) (hm : 0 < ρ)
    (he : 65536*N^9*η = 1) (hn : 0 ≤ N^4*η)
    (ha : |a| ≤ 768*N^5*ρ) (hb : |b| ≤ 768*N^5*ρ)
    (hc : |c| ≤ 768*N^5*ρ) (h : ρ/4 ≤ center) :
    0 < center + N^4*η*(a+b+c) := by
  have t : |N^4*η*(a+b+c)| ≤ 2304/65536*ρ := by
    rw [abs_mul, abs_of_nonneg hn]
    calc
      _ ≤ N^4*η*(2304*N^5*ρ) := by
        apply mul_le_mul_of_nonneg_left _ hn
        linarith [abs_add_le (a+b) c, abs_add_le a b]
      _ = _ := by linarith [congrArg (fun v : ℝ => v*ρ) he]
  linarith [abs_le.mp t]

#print axioms fixed_term
#print axioms flip
#print axioms swap
#print axioms nested
#print axioms lift_inclusion
#print axioms cancel
#print axioms signed_average
#print axioms odd_walk
#print axioms query_error
#print axioms adjacency
#print axioms repair_gain
end DenseCover
