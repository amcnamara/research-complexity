import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ConsistentLengths

/-- Replacing a clipped entry by a private best length cannot decrease
the score, even if the table changes from its maximum to its minimum. -/
theorem clipped (t c c' : ℝ) (h : c ≤ t) (h' : -t ≤ c') :
    -2*t + c ≤ 0 + c' := by linarith

/-- The difference of the two covered prefixes within the current interval.
Here x is measured from the left endpoint and d is the interval length. -/
theorem tent (d x b H : ℝ) (h₁ : 0 ≤ x) (h₂ : x ≤ d)
    (hb : 0 ≤ b) (he : b ≤ H) :
    let v := min (d/2) b
    min x v - max 0 (x - (d-v)) = min (min H (min x (d-x))) b := by
  dsimp only
  have hd : 0 ≤ d := h₁.trans h₂
  have hv : 0 ≤ min (d/2) b := le_min (by linarith) hb
  have hvd : min (d/2) b ≤ d/2 := min_le_left _ _
  have hvb : min (d/2) b ≤ b := min_le_right _ _
  rcases le_total x (min (d/2) b) with h | h
  · rw [min_eq_left h, max_eq_left (by linarith), min_eq_left (show x ≤ d-x by linarith),
      min_eq_right (show x ≤ H by linarith), min_eq_left (show x ≤ b by linarith), sub_zero]
  rw [min_eq_right h]
  rcases le_total x (d - min (d/2) b) with k | k
  · rw [max_eq_left (by linarith), sub_zero]
    have l : min (d/2) b ≤ min H (min x (d-x)) :=
      le_min (hvb.trans he) (le_min h (by linarith))
    apply le_antisymm (le_min l hvb)
    apply le_min _ (min_le_right _ _)
    refine (min_le_left _ _).trans ((min_le_right _ _).trans ?_)
    rcases le_total x (d/2) with hx | hx
    · exact (min_le_left _ _).trans hx
    · exact (min_le_right _ _).trans (by linarith)
  · rw [max_eq_right (by linarith), min_eq_right (show d-x ≤ x by linarith),
      min_eq_right (show d-x ≤ H by linarith), min_eq_left (show d-x ≤ b by linarith)]
    ring

/-- Use the 2-Lipschitz estimate at the true list address. The normalized
address iH/p is denoted by r. The first coordinate of the conclusion
holds at every marker, and the second covers a fully active marker. -/
theorem read (Q : ℝ → ℝ) (H V r p a b : ℝ)
    (hp : 0 ≤ p) (hv : V ≤ H) (hr : r ≤ H) (ha : a ≤ H)
    (hit : Q (4*p*r) = b)
    (lip : ∀ x y, |Q x - Q y| ≤ 2 * |x-y|) :
    let value := 2 * min V ((a+H)/2) - H + Q (4*p*min V r) - 8*p*(H-V)
    value ≤ a+b ∧ (V = H → value = a+b) := by
  dsimp only
  constructor
  · have hs : min V ((a+H)/2) ≤ (a+H)/2 := min_le_right _ _
    have hd : r - min V r ≤ H - V := by
      rcases le_total V r with h | h
      · rw [min_eq_left h]
        linarith
      · rw [min_eq_right h]
        linarith
    have hq := (le_abs_self _).trans (lip (4*p*min V r) (4*p*r))
    rw [hit, abs_of_nonpos (sub_nonpos.mpr (mul_le_mul_of_nonneg_left
      (min_le_right V r) (by linarith : 0 ≤ 4*p)))] at hq
    linarith [mul_le_mul_of_nonneg_left hd hp]
  · intro eq
    rw [eq, min_eq_right (show (a+H)/2 ≤ H by linarith), min_eq_right hr, hit]
    ring

/-- The actual lookup is a difference of two covered prefixes.
Each prefix has Lipschitz constant one and may contain repeated keys. -/
theorem lookup (F : ℝ → ℝ) (H : ℝ) (lip : ∀ x y, |F x - F y| ≤ |x-y|) :
    let Q := fun x => F (x + 2*H) - F x - H
    ∀ x y, |Q x - Q y| ≤ 2 * |x-y| := by
  intro Q x y
  have h := lip (x+2*H) (y+2*H)
  rw [add_sub_add_right_eq_sub] at h
  dsimp only [Q]
  rw [show F (x+2*H) - F x - H - (F (y+2*H) - F y - H) =
    F (x+2*H) - F (y+2*H) - (F x - F y) by ring, two_mul |x-y|]
  exact (abs_sub _ _).trans (add_le_add h (lip x y))

/-- At a surviving direction, the wide net must carry at least the
unexplained fraction. The hypotheses isolate subadditivity, unit cost for
the total and an upper bound on each narrow block in this direction. -/
theorem net {ι T : Type*} [AddCommMonoid T]
    (I : Finset ι) (σ : T → ℝ) (zero : σ 0 = 0)
    (subadd : ∀ a b, σ (a+b) ≤ σ a + σ b)
    (wide : T) (H : ι → T) (ε η : ℝ)
    (total : σ (wide + ∑ i ∈ I, H i) = 1)
    (low : ∀ i ∈ I, σ (H i) ≤ ε) (budget : I.card * ε ≤ η) :
    1 - η ≤ σ wide := by
  classical
  have aux (S : Finset ι) : σ (∑ i ∈ S, H i) ≤ ∑ i ∈ S, σ (H i) := by
    induction S using Finset.induction_on with
    | empty => simp [zero]
    | @insert i S hi ih =>
        rw [Finset.sum_insert hi, Finset.sum_insert hi]
        exact (subadd _ _).trans (add_le_add le_rfl ih)
  have cap : (∑ i ∈ I, σ (H i)) ≤ η := by
    refine (Finset.sum_le_sum low).trans ?_
    simpa [nsmul_eq_mul] using budget
  exact sub_le_iff_le_add.mpr (total ▸
    (subadd _ _).trans (add_le_add le_rfl ((aux I).trans cap)))

/-- Equations (11) and (12). Both residual table norms are at most t.
Any competing score excess bounded by U + P*t loses by at least t
as soon as the guard is at most t. -/
theorem shield (U P t loss : ℝ) (h : max 0 (U + (P+2)*t) ≤ t)
    (excess : loss ≤ U + P*t) : loss ≤ -t := by
  have h' := (le_max_right 0 (U + (P+2)*t)).trans h
  linarith

/-- The two hinge slots of the clipping identity. -/
theorem clamp (H x : ℝ) (h : 0 ≤ H) :
    -H + max 0 (x+H) - max 0 (x-H) = max (-H) (min x H) := by
  rcases le_total x (-H) with h₁ | h₁
  · rw [max_eq_left (show x+H ≤ 0 by linarith), max_eq_left (show x-H ≤ 0 by linarith),
      min_eq_left (by linarith : x ≤ H), max_eq_left h₁]
    ring
  rw [max_eq_right (show 0 ≤ x+H by linarith)]
  rcases le_total x H with h₂ | h₂
  · rw [max_eq_left (by linarith : x-H ≤ 0), min_eq_left h₂, max_eq_right h₁]
    ring
  · rw [max_eq_right (by linarith : 0 ≤ x-H), min_eq_right h₂,
      max_eq_right (by linarith : -H ≤ H)]
    ring

/-- The admissible cases at a probe are zero adjoint or passing bits.
At a suppressed baseline the bits agree. The two individual contributions
sum to the true difference, their product vanishes and the coefficient
passed back into the guard is zero. -/
theorem concentrate (z t u v : ℝ) (base : t = 0 ∨ t = 1)
    (probe : z = 0 ∨ (u = 1 ∧ v = 0)) :
    z*(u-t) + (-z)*(v-t) = z ∧
    (z*(u-t))*((-z)*(v-t)) = 0 ∧
    -z + z*u + z*v = 0 := by
  rcases probe with rfl | ⟨rfl, rfl⟩
  · simp
  rcases base with rfl | rfl <;> simp

#print axioms shield
#print axioms clamp
#print axioms concentrate
#print axioms clipped
#print axioms tent
#print axioms read
#print axioms lookup
#print axioms net

end ConsistentLengths
