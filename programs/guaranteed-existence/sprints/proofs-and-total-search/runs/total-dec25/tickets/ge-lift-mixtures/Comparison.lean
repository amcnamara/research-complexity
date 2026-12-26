import Mathlib.Data.Real.Archimedean
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Comparison of two cell scores from single-label inequalities. -/
namespace MixtureComparison
open Finset
noncomputable section

def SubOn (a : ℝ → ℝ) (h : ℝ) : Prop :=
  ∀ x y, 0 ≤ x → 0 ≤ y → x + y ≤ h → a (x+y) ≤ a x + a y

/-- Remove copies of a nonpositive period, using only subadditivity. -/
private theorem shorten {g : ℝ → ℝ} {h v : ℝ}
    (sub : SubOn g h) (hv : 0 < v) (step : g v ≤ 0)
    (x : ℝ) (lo : 0 ≤ x) (hi : x ≤ h) :
    ∃ s, 0 ≤ s ∧ s ≤ v ∧ g x ≤ g s := by
  obtain ⟨k, hk⟩ := exists_nat_gt (x/v)
  have bound : x < (k:ℝ) * v := (div_lt_iff₀ hv).mp hk
  clear hk
  induction k generalizing x with
  | zero =>
    simp only [Nat.cast_zero, zero_mul] at bound
    exact (not_lt_of_ge lo bound).elim
  | succ k ih =>
    by_cases small : x ≤ v
    · exact ⟨x, lo, small, le_rfl⟩
    push_cast at bound
    have low : 0 ≤ x-v := by linarith
    obtain ⟨s, sl, sh, c⟩ := ih (x-v) low (by linarith) (by linarith)
    have u := sub (x-v) v low hv.le (by linarith)
    rw [sub_add_cancel] at u
    exact ⟨s, sl, sh, by linarith⟩

/-- A complementary-pair bound controls every longer length, with no continuity. -/
private theorem wrap {g : ℝ → ℝ} {h v C A : ℝ}
    (sub : SubOn g h) (hv : 0 < v) (vh : v ≤ h) (step : g v ≤ 0)
    (bound : ∀ x, 0 ≤ x → x ≤ h → g x ≤ A)
    (pair : ∀ t, 0 ≤ t → t ≤ v → g t + g (v-t) ≤ C) :
    g h ≤ C := by
  let S := g '' Set.Icc 0 v
  have ne : S.Nonempty := ⟨g 0, 0, ⟨le_rfl, hv.le⟩, rfl⟩
  have below : BddBelow S := by
    refine ⟨g h - A, ?_⟩
    rintro _ ⟨t, ⟨tl, th⟩, rfl⟩
    have u := sub (h-t) t (by linarith) tl (by linarith)
    rw [sub_add_cancel] at u
    linarith [bound (h-t) (by linarith) (by linarith)]
  have inf : g h - C + sInf S ≤ sInf S := by
    apply le_csInf ne
    rintro _ ⟨t, ⟨tl, th⟩, rfl⟩
    obtain ⟨s, sl, sh, c⟩ := shorten sub hv step (h-t) (by linarith) (by linarith)
    have u := sub (h-t) t (by linarith) tl (by linarith)
    rw [sub_add_cancel] at u
    have m : sInf S ≤ g (v-s) :=
      csInf_le below ⟨v-s, ⟨by linarith, by linarith⟩, rfl⟩
    linarith [pair s sl sh]
  linarith

/-- A line charge L constrains a heavy cell at h and its neighbor at any v ≤ h.
The upper bound A need not be sharp or uniform in dimension. -/
theorem compareHeights {a b : ℝ → ℝ} {h v L A : ℝ}
    (hv : 0 < v) (vh : v ≤ h) (sa : SubOn a h) (sb : SubOn b h)
    (bound : ∀ x, 0 ≤ x → x ≤ h → a x ≤ A)
    (line : ∀ x, 0 ≤ x → x ≤ v → a x + b x ≤ L) :
    v * a h + h * b v ≤ (h + v) * L := by
  let g (x : ℝ) := v * a x - x * (L - b v)
  have sub : SubOn g h := by
    intro x y hx hy xy
    dsimp [g]
    linarith [mul_le_mul_of_nonneg_left (sa x y hx hy xy) hv.le]
  have step : g v ≤ 0 := by
    dsimp [g]
    linarith [mul_le_mul_of_nonneg_left (line v hv.le le_rfl) hv.le]
  have upper : ∀ x, 0 ≤ x → x ≤ h → g x ≤ v * A + h * |L - b v| := by
    intro x xl xh
    dsimp [g]
    have u := mul_le_mul_of_nonneg_left (bound x xl xh) hv.le
    have p := mul_le_mul_of_nonneg_left (neg_le_abs (L - b v)) xl
    have q := mul_le_mul_of_nonneg_right xh (abs_nonneg (L - b v))
    linarith
  have pair : ∀ t, 0 ≤ t → t ≤ v → g t + g (v-t) ≤ v * L := by
    intro t tl th
    have f := sb (v-t) t (by linarith) tl (by linarith)
    rw [sub_add_cancel] at f
    have w : a t + a (v-t) ≤ 2 * L - b v := by
      linarith [line t tl th, line (v-t) (by linarith) (by linarith)]
    dsimp [g]
    linarith [mul_le_mul_of_nonneg_left w hv.le]
  have W := wrap sub hv vh step upper pair
  dsimp [g] at W
  linarith

private theorem copies {f : ℝ → ℝ} (zero : f 0 = 0) (sub : SubOn f 1)
    (t : ℝ) (ht : 0 ≤ t) (k : ℕ) (hk : (k : ℝ) * t ≤ 1) :
    f ((k : ℝ) * t) ≤ k * f t := by
  induction k with
  | zero => simp [zero]
  | succ k ih =>
    rw [Nat.cast_succ, add_mul, one_mul] at hk ⊢
    have u := sub ((k : ℝ) * t) t (mul_nonneg (Nat.cast_nonneg _) ht) ht hk
    linarith [ih (by linarith)]

/-- Absolute cost obstruction. The tests used are unit point masses and
uniform weight 1/4. Coordinates r encode the three word heights. -/
theorem absolute {X : Type*} (I : Finset X) (r : X → ℕ) (f : X → ℝ → ℝ)
    (t B : ℝ) (k : ℕ) (ht : 0 < t) (unit : (k : ℝ) * t = 1)
    (uniform : (I.card : ℝ) * t = 1/4)
    (profile : ∑ z ∈ I, (r z : ℝ) * t = 1)
    (size : ∀ z ∈ I, (r z : ℝ) ≤ 9)
    (atom : ∀ z ∈ I, (r z : ℝ) * t ≤ 1)
    (zero : ∀ z ∈ I, f z 0 = 0) (sub : ∀ z ∈ I, SubOn (f z) 1)
    (point : ∀ z ∈ I, -B ≤ f z 1)
    (flat : ∑ z ∈ I, f z t ≤ B) :
    ∑ z ∈ I, f z ((r z : ℝ) * t) ≤ (41/4)*B := by
  have p : ∀ z ∈ I, f z ((r z : ℝ) * t) ≤
      9 * f z t + (9*t - (r z : ℝ)*t)*B := by
    intro z hz
    have c := copies (zero z hz) (sub z hz) t ht.le k unit.le
    rw [unit] at c
    have lower : 0 ≤ f z t + t*B := by
      have w := mul_le_mul_of_nonneg_left ((point z hz).trans c) ht.le
      linarith [congrArg (fun x => x * f z t) unit]
    have w := copies (zero z hz) (sub z hz) t ht.le (r z) (atom z hz)
    linarith [mul_nonneg (sub_nonneg.mpr (size z hz)) lower]
  have u := sum_le_sum p
  rw [sum_add_distrib, ← mul_sum, ← sum_mul, sum_sub_distrib,
      profile, sum_const, nsmul_eq_mul] at u
  have v : (I.card : ℝ) * (9*t) = 9/4 := by linarith
  rw [v] at u
  linarith

/-- Average any translated family on which the label charge holds. -/
theorem uniformCover {X T : Type*} (I : Finset X) (J : Finset T)
    (a : X → ℝ) (mask : T → X → ℝ) (p B : ℝ)
    (nonempty : J.Nonempty)
    (incidence : ∀ z ∈ I, ∑ t ∈ J, mask t z = J.card * p)
    (charge : ∀ t ∈ J, ∑ z ∈ I, mask t z * a z ≤ B) :
    p * ∑ z ∈ I, a z ≤ B := by
  have h := sum_le_sum charge
  rw [sum_comm, sum_const, nsmul_eq_mul] at h
  have eq : ∑ z ∈ I, ∑ t ∈ J, mask t z * a z =
      (J.card : ℝ) * (p * ∑ z ∈ I, a z) := by
    rw [← mul_assoc, mul_sum]
    exact sum_congr rfl fun z hz => by rw [← sum_mul, incidence z hz]
  rw [eq] at h
  exact le_of_mul_le_mul_left h (Nat.cast_pos.mpr (card_pos.mpr nonempty))

/-- After division by B, a is the heavy cell score, b and c the two
adjacent scores, d the opposite score, e the raised b score.  D is the
inverse square of the central fraction, L and J the two pair prices.
s is the rounded fraction j/m with an error below w = 1/m. -/
theorem calibrated (a b c d e D L J s w : ℝ)
    (low : 0 ≤ s) (high : s ≤ 2/225) (rounding : 2/225 ≤ s+w)
    (D0 : 0 ≤ D) (heavy : a ≤ D/4)
    (first : b + a/3 ≤ L) (second : c + a/3 ≤ L)
    (opp : d + a/9 ≤ J) (raised : e + a ≤ L) :
    (1-2*s)*a + (1-3*s)*b + 3*s*e + c + d ≤
      (7/150)*D + 2*L + J + w*D := by
  have bb := mul_le_mul_of_nonneg_left first (show 0 ≤ 1-3*s by linarith)
  have ee := mul_le_mul_of_nonneg_left raised (show 0 ≤ 3*s by linarith)
  have aa := mul_le_mul_of_nonneg_left heavy (show 0 ≤ 2/9-4*s by linarith)
  linarith [mul_le_mul_of_nonneg_right rounding D0]

end
end MixtureComparison

#print axioms MixtureComparison.compareHeights
#print axioms MixtureComparison.absolute
#print axioms MixtureComparison.uniformCover
#print axioms MixtureComparison.calibrated
