import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DenseTriples.Projection

/- Conservation and control of the smaller return. Swap input names
   at a comparator whose true smaller key occupies the second wire. -/
theorem growth (a b c d : ℝ) (h : a+b=c+d) :
    c^2 + d^2 - a^2 - b^2 = 2*(a-c)*(b-c) := by
  rw [show d = a+b-c by linarith]
  ring

theorem gate (a b c d p q E : ℝ) (hpq : p+1 ≤ q) (he : E ≤ 3/16)
    (ha : |a-p| ≤ E) (hb : |b-q| ≤ E)
    (hc : c ≤ a) (hs : a+b=c+d) :
    a+1/2 ≤ b ∧ a-c ≤ 2*(a-c)*(b-c) ∧
    |c-p| ≤ E + 2*(a-c)*(b-c) ∧ |d-q| ≤ E + 2*(a-c)*(b-c) := by
  rw [abs_le] at ha hb
  have sep : a+1/2 ≤ b := by linarith
  have h : a-c ≤ 2*(a-c)*(b-c) := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hc) (show 0 ≤ b-c-1/2 by linarith)]
  refine ⟨sep, h, ?_, ?_⟩ <;> rw [abs_le] <;> constructor <;> linarith

theorem energy {ι : Type} [Fintype ι] (N ρ : ℝ) (hN : 0 ≤ N)
    (p x : ι → ℝ) (hp : ∀ i, |p i| ≤ N) (hx : ∀ i, |x i| ≤ N)
    (hmiss : ∑ i, |x i-p i| ≤ N*ρ) :
    ∑ i, ((p i)^2-(x i)^2) ≤ 2*N^2*ρ := by
  calc
    _ ≤ ∑ i, (2*N)*|x i-p i| := by
      apply Finset.sum_le_sum
      intro i _
      have h : |p i + x i| ≤ 2*N := by
        linarith [abs_add_le (p i) (x i), hp i, hx i]
      calc
        _ ≤ |(p i+x i)*(x i-p i)| := by
          linarith [neg_le_abs ((p i+x i)*(x i-p i))]
        _ ≤ _ := by rw [abs_mul]; exact mul_le_mul_of_nonneg_right h (abs_nonneg _)
    _ = 2*N*∑ i, |x i-p i| := (Finset.mul_sum ..).symm
    _ ≤ 2*N*(N*ρ) := mul_le_mul_of_nonneg_left hmiss (by linarith)
    _ = _ := by ring

theorem reverse_step (a b c E T U V U' V' u v : ℝ)
    (hs : a-c ≤ 2*(a-c)*(b-c)) (hu : |U'-U| ≤ a-c)
    (hv : |V'-V| ≤ a-c) (hU : |U-u| ≤ E) (hV : |V-v| ≤ E)
    (ht : T = E+2*(a-c)*(b-c)) :
    |U'-u| ≤ T ∧ |V'-v| ≤ T := by
  rw [abs_le] at hu hv hU hV
  rw [abs_le, abs_le]
  constructor <;> constructor <;> linarith

theorem two_pass (A A' R a a' T : ℝ) (ha : |A-a| ≤ 2*T)
    (ha' : |A'-a'| ≤ 2*T) (hr : |R-A'| ≤ 2*T) :
    |A-R-(a-a')| ≤ 6*T := by
  rw [abs_le] at ha ha' hr ⊢
  constructor <;> linarith

theorem repair_block (w b u v t : ℝ) (hu : |b-u| ≤ 6*t) (hv : |b-v| ≤ 6*t)
    (hd : |-w/2 + (u+v)/2| ≤ 6*t) :
    |b-w/2| ≤ 12*t := by
  rw [abs_le] at hu hv hd ⊢
  constructor <;> linarith

/-- Both bounds are normalized by multiplying the reading by N.
    For the correction use the bound on each of the three entries. -/
theorem correction (N η ρ a b c : ℝ) (he : 1024*N^3*η = 1) (hn : 0 ≤ N*η)
    (ha : |a| ≤ 32*N^2*ρ) (hb : |b| ≤ 32*N^2*ρ) (hc : |c| ≤ 32*N^2*ρ) :
    |N*η*(a+b+c)| ≤ (3/32)*ρ := by
  rw [abs_mul, abs_of_nonneg hn]
  calc
    _ ≤ N*η*(96*N^2*ρ) := by
      apply mul_le_mul_of_nonneg_left _ hn
      linarith [abs_add_le (a+b) c, abs_add_le a b]
    _ = (3/32)*ρ := by linarith [congrArg (fun y : ℝ => y * ρ) he]

theorem margin (ρ center change drift : ℝ) (hc : ρ/2 ≤ center)
    (hb : |change| ≤ 3*ρ/32) (hd : |drift| ≤ 4*ρ/16) :
    5*ρ/32 ≤ center+change+drift := by
  rw [abs_le] at hb hd
  linarith

theorem paired (w u : ℝ) : (w/2-w/6) + (u-w/6) + (-u-w/6) = 0 := by ring

theorem support {ι : Type} [Fintype ι] (θ u : ι → ℝ) (w : ℝ)
    (hw : 0 ≤ w) (hw' : w ≤ 1) (hu : ∀ i, |u i| ≤ w) :
    (∑ i, θ i * u i) - w/2 ≤ max 0 ((∑ i, |θ i|) - 1/2) := by
  have h : ∑ i, θ i*u i ≤ (∑ i, |θ i|)*w := by
    rw [Finset.sum_mul]
    apply Finset.sum_le_sum
    intro i _
    calc
      _ ≤ |θ i * u i| := le_abs_self _
      _ ≤ _ := by rw [abs_mul]; exact mul_le_mul_of_nonneg_left (hu i) (abs_nonneg _)
  have h' : (∑ i, θ i*u i) - w/2 ≤ ((∑ i, |θ i|)-1/2)*w := by linarith
  refine h'.trans ?_
  rcases le_total ((∑ i, |θ i|)-1/2) 0 with hz|hz
  · exact (mul_nonpos_of_nonpos_of_nonneg hz hw).trans (le_max_left _ _)
  · exact (mul_le_of_le_one_right hz hw').trans (le_max_right _ _)

theorem corner {ι : Type} [Fintype ι] (θ : ι → ℝ) (w : ℝ) :
    (∑ i, θ i * (if 0 ≤ θ i then w else -w)) - w/2 = ((∑ i, |θ i|)-1/2)*w := by
  rw [sub_mul, Finset.sum_mul, show (1:ℝ)/2*w = w/2 by ring]
  congr 1
  apply Finset.sum_congr rfl
  intro i _
  split
  next h => rw [abs_of_nonneg h]
  next h => rw [abs_of_neg (lt_of_not_ge h)]; ring

#print axioms growth
#print axioms gate
#print axioms energy
#print axioms reverse_step
#print axioms two_pass
#print axioms repair_block
#print axioms correction
#print axioms margin
#print axioms paired
#print axioms support
#print axioms corner

end DenseTriples.Projection
