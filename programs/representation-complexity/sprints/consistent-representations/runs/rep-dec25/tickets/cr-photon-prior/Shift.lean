import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
Binomial averaging for the threshold converse. Here n = k - 1.
The pointwise estimates on a row are inputs to the final lemma.
-/

namespace PhotonPrior
open Finset

def mass (n : ℕ) (p : ℝ) (i : ℕ) : ℝ :=
  p^i * (1-p)^(n-i) * (n.choose i : ℝ)

def avg (n : ℕ) (p : ℝ) (f : ℕ → ℝ) : ℝ :=
  ∑ i ∈ range (n+1), mass n p i * f i

theorem total (n : ℕ) (p : ℝ) :
    ∑ i ∈ range (n+1), mass n p i = 1 := by
  simpa only [mass, one_pow, show p + (1-p) = 1 by ring] using
    (add_pow p (1-p) n).symm

theorem shiftMass (n i : ℕ) (p : ℝ) :
    mass (n+1) p (i+1) * (↑i+1) = (↑n+1)*p * mass n p i := by
  have hc : ((n+1).choose (i+1) : ℝ) * (↑i+1) = (↑n+1)*(n.choose i : ℝ) := by
    exact_mod_cast (Nat.succ_mul_choose_eq n i).symm
  unfold mass
  rw [Nat.add_sub_add_right, pow_succ, mul_assoc (_ * _) _ _, hc]
  ring

theorem shift (n : ℕ) (p : ℝ) (g : ℕ → ℝ) :
    avg (n+1) p (fun i => (i : ℝ) * g i) =
      (↑n+1)*p * avg n p (fun i => g (i+1)) := by
  unfold avg
  rw [sum_range_succ', mul_sum]
  simp only [Nat.cast_zero, zero_mul, mul_zero, add_zero, Nat.cast_add, Nat.cast_one]
  apply sum_congr rfl
  intro i _
  rw [← mul_assoc, shiftMass, mul_assoc]

theorem first (n : ℕ) (p : ℝ) : avg n p (fun i => (i : ℝ)) = n*p := by
  cases n with
  | zero => simp [avg]
  | succ n =>
    simpa only [mul_one, Nat.cast_succ, avg, total] using shift n p (fun _ => 1)

theorem affine (n : ℕ) (p a b : ℝ) :
    avg n p (fun i => a*(i : ℝ) + b) = a*(n*p) + b := by
  rw [← first n p]
  unfold avg
  simp only [mul_add, ← mul_assoc, sum_add_distrib]
  rw [← sum_mul, total, one_mul, mul_sum]
  congr 1
  apply sum_congr rfl
  intro i _
  ring


theorem central (n : ℕ) (p t : ℝ) :
    avg (n+1) p (fun i => (t*(i : ℝ) - t*((↑n+1)*p))^2) =
      t^2 * ((↑n+1)*p) * (1-p) := by
  let c := (↑n+1)*p
  have h := shift n p (fun i => t^2 * (i : ℝ) + (-2*t^2*c))
  have key : avg n p (fun i => t^2 * ((↑(i+1 : ℕ)) : ℝ) + (-2*t^2*c)) =
      t^2*(↑n*p) + (t^2-2*t^2*c) := by
    rw [← affine n p (t^2) (t^2-2*t^2*c)]
    congr 1
    funext i
    push_cast
    ring
  rw [key] at h
  calc
    _ = avg (n+1) p (fun i => (i : ℝ) * (t^2 * (i : ℝ) + (-2*t^2*c))) +
        (∑ i ∈ range (n+1+1), mass (n+1) p i) * (t*c)^2 := by
      unfold avg
      rw [sum_mul, ← sum_add_distrib]
      apply sum_congr rfl
      intro i _
      dsimp [c]
      ring
    _ = _ := by rw [h, total]; dsimp [c]; ring

/-- The reciprocal tilt, with an arbitrary function of shifted occupancy. -/
theorem reciprocal (n : ℕ) (p : ℝ) (f : ℕ → ℝ) :
    (↑n+1)*p * avg n p (fun i => f (i+1) / (↑i+1)) =
      ∑ i ∈ range (n+1), mass (n+1) p (i+1) * f (i+1) := by
  unfold avg
  rw [mul_sum]
  apply sum_congr rfl
  intro i _
  rw [← mul_assoc, ← shiftMass, mul_assoc, mul_div_cancel₀ _ (by positivity : (↑i+1 : ℝ) ≠ 0)]


/-- If h is small near the center, rare rows cost only a variance term.
    In (5), h is the squared Hellinger distance and G is a bound for
    the good rows. D measures the threshold's distance from the mean. -/
theorem outsideMean (n : ℕ) (p t D G : ℝ) (h : ℕ → ℝ)
    (hp : 0 < p) (hp' : p ≤ 1) (ht : 0 ≤ t) (hd : 0 ≤ D) (hg : 0 ≤ G)
    (count : ∀ i, h i ≤ t/(↑i+1))
    (good : ∀ i, |t*↑(i+1 : ℕ) - t*((↑n+1)*p)| ≤ D/4 → h i ≤ G) :
    (↑n+1)*p * (D^2 * (avg n p h - G)) ≤
      16*t * (t^2 * ((↑n+1)*p) * (1-p)) := by
  let f := fun i : ℕ => (t*(i : ℝ) - t*((↑n+1)*p))^2
  have point (i : ℕ) :
      D^2 * (h i - G) ≤ 16*t * (f (i+1) / (↑i+1)) := by
    by_cases hi : |t*↑(i+1 : ℕ) - t*((↑n+1)*p)| ≤ D/4
    · have hneg := sub_nonpos.mpr (good i hi)
      apply le_trans (mul_nonpos_of_nonneg_of_nonpos (sq_nonneg D) hneg)
      dsimp [f]
      positivity
    · have hs := pow_le_pow_left₀ (show 0 ≤ D/4 by positivity) (le_of_not_ge hi) 2
      rw [sq_abs] at hs
      have hsq : D^2 ≤ 16*f (i+1) := by dsimp [f]; linarith
      calc
        _ ≤ D^2 * (t / (↑i+1)) :=
          mul_le_mul_of_nonneg_left ((sub_le_self _ hg).trans (count i)) (sq_nonneg D)
        _ ≤ 16*f (i+1) * (t / (↑i+1)) := mul_le_mul_of_nonneg_right hsq (by positivity)
        _ = _ := by ring
  have av : D^2 * (avg n p h - G) ≤
      16*t * avg n p (fun i => f (i+1) / (↑i+1)) := by
    have sub : avg n p h - G = avg n p (fun i => h i - G) := by
      unfold avg
      simp only [mul_sub, sum_sub_distrib, ← sum_mul, total, one_mul]
    rw [sub]
    unfold avg
    rw [mul_sum, mul_sum]
    apply sum_le_sum
    intro i _
    have hmass : 0 ≤ mass n p i := by
      have := sub_nonneg.mpr hp'
      unfold mass
      positivity
    rw [mul_left_comm, mul_left_comm (16*t)]
    exact mul_le_mul_of_nonneg_left (point i) hmass
  refine (mul_le_mul_of_nonneg_left av (show 0 ≤ (↑n+1)*p by positivity)).trans ?_
  rw [mul_left_comm _ (16*t), reciprocal, ← central n p t]
  change 16*t * _ ≤ 16*t * avg (n+1) p f
  unfold avg
  conv_rhs => rw [sum_range_succ']
  have hf : f 0 = (t*(↑(0 : ℕ)) - t*((↑n+1)*p))^2 := rfl
  have := sub_nonneg.mpr hp'
  rw [hf]
  exact mul_le_mul_of_nonneg_left (le_add_of_nonneg_right (by unfold mass; positivity))
    (by positivity)

#print axioms PhotonPrior.shiftMass
#print axioms PhotonPrior.central
#print axioms PhotonPrior.reciprocal
#print axioms PhotonPrior.outsideMean

end PhotonPrior
