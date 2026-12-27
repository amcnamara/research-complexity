import Frame
import Fixed
import Random

/-!
A single comparison for both reports. Select any representative
table of a nonempty report fiber. Adapt the weighted bias calculation
of sb-random-width/Random.lean at 2c3f0fc7d6bd03983a743dbe6257d005a9b5ea38.
-/

namespace TwoIntervals
open Real FullRead Finset TableChoice
open scoped Classical

variable {n : ℕ} {S X R : Type} [Fintype X] [Fintype R]

def Predicts (M : Machine n S) (B : Table n → X) : Prop :=
  ∀ V Y, B V = B Y → ∀ a, M.run (diag a V) (len n) = M.run (diag a Y) (len n)

theorem one (M : Machine n S) (B : Table n → X) (correct : Predicts M B) :
    6 * Adaptive.total M - (2:ℝ)^n ≤ 18 * log (Fintype.card X) := by
  letI : Nonempty X := ⟨B (fun _ => false)⟩
  let D (x : X) (a : Addr n) := M.answer (M.run (diag a (Function.invFun B x)) (len n))
  have same (V : Table n) (a : Addr n) :
      D (B V) a = M.answer (M.run (diag a V) (len n)) := by
    have pre : B (Function.invFun B (B V)) = B V := Function.invFun_eq ⟨V,rfl⟩
    exact congrArg M.answer (correct _ _ pre a)
  let g := score B D
  have e := energy B D
  change (∑ a, g a ^ 2) ≤ 2 * log (Fintype.card X) at e
  have identity : Adaptive.total M = ∑ a, g a := by
    simp only [Adaptive.total,g,score,same]
  have h : (∑ a, (6 * g a - 1)) ≤ 9 * ∑ a, g a ^ 2 := by
    rw [Finset.mul_sum]
    refine sum_le_sum fun a _ => ?_
    linarith only [sq_nonneg (3 * g a - 1)]
  rw [sum_sub_distrib, ← Finset.mul_sum, sum_const, card_univ, nsmul_eq_mul,
    mul_one, ← identity] at h
  simp only [Addr,Fintype.card_fun,Fintype.card_bool,Fintype.card_fin,
    Nat.cast_pow,Nat.cast_ofNat] at h
  linarith only [h,e]

theorem mixture (M : R → Machine n S) (p : R → ℝ)
    (hp : ∀ r, 0 ≤ p r) (unit : ∑ r, p r = 1) (good : Adaptive.average M p)
    (B : R → Table n → X) (correct : ∀ r, Predicts (M r) (B r)) :
    (2:ℝ)^n ≤ 18 * log (Fintype.card X) := by
  have b := sum_le_sum (s := univ) (fun r _ =>
    mul_le_mul_of_nonneg_left (one (M r) (B r) (correct r)) (hp r))
  simp_rw [mul_sub, mul_left_comm (p _) (6:ℝ)] at b
  rw [sum_sub_distrib, ← Finset.mul_sum, ← Finset.sum_mul, unit, one_mul,
    ← Finset.sum_mul, unit, one_mul] at b
  unfold Adaptive.average at good
  linarith only [good,b]

def exits (n w : ℕ) := ((len n+1)*w)^w
def frames (n w : ℕ) := ((2^w)^(2*n+1) * exits n w)
def reports (n w : ℕ) := frames n w * (frames n w)^w

variable [Fintype S]

theorem two_card :
    Fintype.card (Two n S) = reports n (Fintype.card S) := by
  simp [Two,Frame,Jump,Destination,Fintype.card_fun,reports,frames,exits]

theorem fixed_card :
    Fintype.card (Jump n S × Jump n S) = exits n (Fintype.card S) ^ 2 := by
  simp [Jump,Destination,Fintype.card_fun,exits,pow_two]

theorem adaptive_alphabet (M : R → Machine n S) (p : R → ℝ)
    (hp : ∀ r, 0 ≤ p r) (unit : ∑ r, p r = 1) (good : Adaptive.average M p)
    (fresh : ∀ r, (M r).Fresh) (cap : ∀ r, (M r).Capped 2) :
    (2:ℝ)^n ≤ 18 * log (reports n (Fintype.card S)) := by
  rw [← two_card]
  exact mixture M p hp unit good (fun r => (M r).reportTwo)
    (fun r => (M r).two_equal (fresh r) (cap r))

theorem fixed_alphabet (M : R → Machine n S) (p : R → ℝ)
    (hp : ∀ r, 0 ≤ p r) (unit : ∑ r, p r = 1) (good : Adaptive.average M p)
    (starts : ∀ r, ∃ t u, (M r).Fixed t u) :
    (2:ℝ)^n ≤ 18 * log (↑(exits n (Fintype.card S) ^ 2 : ℕ) : ℝ) := by
  choose t u spec using starts
  rw [← fixed_card]
  exact mixture M p hp unit good (fun r => (M r).reportFixed (t r) (u r))
    (fun r => (M r).fixed_equal (spec r))

#print axioms adaptive_alphabet
#print axioms fixed_alphabet
end TwoIntervals
