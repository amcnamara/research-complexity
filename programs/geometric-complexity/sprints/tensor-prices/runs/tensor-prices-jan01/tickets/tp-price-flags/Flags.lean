import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Scalar and finite-sum steps in the payment and the two-anchor reduction. -/
namespace FlagPrice
open Finset

/-- For a false OR, both children are paid in full. -/
theorem orPayment (a b c q : ℝ) (hle : c ≤ a + b) (hq : 0 ≤ q) :
    a*q + b*q - c*q = (a+b-c)*q ∧ 0 ≤ (a+b-c)*q := by
  exact ⟨by ring, mul_nonneg (sub_nonneg.mpr hle) hq⟩

/-- For an AND the demand can be distributed over false children. -/
theorem andPayment (a b c q t u : ℝ) (ha : c ≤ a) (hb : c ≤ b)
    (ht : 0 ≤ t) (hu : 0 ≤ u) (h : t+u=q) :
    a*t + b*u - c*q = (a-c)*t + (b-c)*u ∧ 0 ≤ (a-c)*t ∧ 0 ≤ (b-c)*u := by
  refine ⟨?_, mul_nonneg (sub_nonneg.mpr ha) ht, mul_nonneg (sub_nonneg.mpr hb) hu⟩
  rw [← h]
  ring

variable {G I : Type*} [Fintype G] [Fintype I]

/-- Demands can merge at gates. gatePay and leafPay give the total sent
    on all occurrences of each particular child. -/
theorem shared (gatePay : G → G → ℝ) (leafPay : G → I → ℝ)
    (d v inject : G → ℝ) (x : I → ℝ)
    (hd : ∀ j, d j = inject j + ∑ g, gatePay g j)
    (ho : ∑ j, v j * inject j = 1) :
    ∑ i, x i * ∑ g, leafPay g i =
      1 + ∑ g, ((∑ j, v j * gatePay g j) + (∑ i, x i * leafPay g i) - v g * d g) := by
  have h : ∑ j, v j * d j = 1 + ∑ g, ∑ j, v j * gatePay g j := by
    calc
      _ = ∑ j, (v j * inject j + ∑ g, v j * gatePay g j) :=
        sum_congr rfl (fun j _ => by rw [hd, mul_add, mul_sum])
      _ = _ := by rw [sum_add_distrib, ho, sum_comm]
  have h' : ∑ i, x i * ∑ g, leafPay g i = ∑ g, ∑ i, x i * leafPay g i := by
    simp only [mul_sum]
    rw [sum_comm]
  rw [h', sum_sub_distrib, sum_add_distrib, h]
  ring

/-- Projection of the pure hit polynomial after the two anchor bits
    contribute a hits and the selected data contribute j. -/
noncomputable def loss (x : ℝ) : ℝ := 1 - x + x*(x-1)/2

theorem projected (a j : ℝ) :
    loss (a+j) = loss a - (1-a)*j + j*(j-1)/2 := by
  unfold loss
  ring

/-- The sum of smaller signs suffices when the total singleton
    demand reaches twice the mass. -/
theorem deletion (smaller card F m demand : ℝ)
    (h : smaller = (card-2)*F + 2*m - demand)
    (h0 : 0 ≤ smaller) (hc : 2 < card) (ht : 2*m ≤ demand) : 0 ≤ F := by
  apply nonneg_of_mul_nonneg_right _ (sub_pos.mpr hc)
  linarith

/-- The two conditional bounds when both anchors were optional. -/
theorem twoAnchors (m a b pair x xa xb triple C A B Y X Ya Yb τ : ℝ)
    (hm : m ≤ C+τ) (ha : A-τ ≤ a) (hb : B-τ ≤ b) (hab : pair ≤ Y+τ)
    (hx : X-τ ≤ x) (hxa : xa ≤ Ya+τ) (hxb : xb ≤ Yb+τ)
    (h3 : 0 ≤ triple) :
    m-a-b+pair ≤ C-A-B+Y+4*τ ∧ X-Ya-Yb-3*τ ≤ x-xa-xb+triple := by
  constructor <;> linarith

/-- Zero or one missing anchor is included by using zero dummy moments.
    Cap after restriction to any set of data positions. -/
theorem cap (b w : I → ℝ) (s mass C τ : ℝ)
    (h : ∀ i, b i - 3*τ ≤ w i)
    (hm : mass ≤ C+4*τ) (hs : 0 ≤ s) (hc : (∑ i, w i) ≤ s*mass) :
    (∑ i, b i) - (Fintype.card I : ℝ) * (3*τ) ≤ s*(C+4*τ) := by
  have hsum := sum_le_sum (s := (univ : Finset I)) (fun i _ => h i)
  rw [sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul] at hsum
  exact hsum.trans (hc.trans (mul_le_mul_of_nonneg_left hm hs))

/-- Scalar endpoint of the lower bound, with normalized allowance e
    and total errors from singleton demands denoted by err. -/
theorem requiredCap (s C e demand err t : ℝ) (hs : 0 ≤ s) (ht : 0 < t)
    (hC : C+4*e ≤ 11/10) (hd : 9*t/10 ≤ demand) (herr : err ≤ t/10)
    (h : demand-err ≤ s*(C+4*e)) : t/2 < s := by
  linarith [mul_le_mul_of_nonneg_left hC hs]

theorem layerGap (p₀ p₁ p₂ : ℝ) (h0 : 99/100 ≤ p₀)
    (h1 : p₁ ≤ 1/25) (h2 : -(1/25) ≤ p₂) :
    2/5 < (p₂-p₀)/2 - (p₁-p₀) := by
  linarith

#print axioms orPayment
#print axioms andPayment
#print axioms shared
#print axioms projected
#print axioms deletion
#print axioms twoAnchors
#print axioms cap
#print axioms requiredCap
#print axioms layerGap
end FlagPrice
