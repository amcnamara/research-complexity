import Mathlib.Tactic

/-! First moment estimates for exact slack under two shifted block changes.
The probability input is the one-block interpolation of the mean. -/

namespace NestedRanks

noncomputable def w (x : ℤ) : ℝ := (2 : ℝ) ^ x

theorem w_pos (x : ℤ) : 0 < w x := by unfold w; positivity

theorem w_mul (x y : ℤ) : w x * w y = w (x + y) := by
  exact (zpow_add₀ (by norm_num : (2 : ℝ) ≠ 0) x y).symm

theorem w_mono {x y : ℤ} (h : x ≤ y) : w x ≤ w y :=
  zpow_le_zpow_right₀ (by norm_num : (1 : ℝ) ≤ 2) h

/-- The exact fraction for a nonzero block vector is at most its
unconditioned coordinate probability. -/
theorem fraction {k l : ℤ} (hk : 0 ≤ k) (hkl : k ≤ l) (hl : 0 < l) :
    0 ≤ (w k - 1) / (w l - 1) ∧ (w k - 1) / (w l - 1) ≤ w (k - l) := by
  have h : (1 : ℝ) < w l := by
    apply lt_of_lt_of_le _ (w_mono (show 1 ≤ l by omega))
    norm_num [w]
  have g : (1 : ℝ) ≤ w k := by simpa [w] using w_mono hk
  have f : w (k-l) ≤ 1 := by
    simpa [w] using w_mono (show k-l ≤ 0 by omega)
  refine ⟨div_nonneg (by linarith) (by linarith), (div_le_iff₀ (by linarith)).2 ?_⟩
  rw [mul_sub, w_mul, sub_add_cancel, mul_one]
  linarith

theorem mix {A B : ℝ} {k l : ℤ} (hA : 0 ≤ A) (hB : 0 ≤ B)
    (hk : 0 ≤ k) (hkl : k ≤ l) (hl : 0 < l) :
    A + (w k - 1) / (w l - 1) * (B - A) ≤ A + w (k-l) * B := by
  have p := fraction hk hkl hl
  exact add_le_add le_rfl ((mul_le_mul_of_nonneg_left (sub_le_self B hA) p.1).trans
    (mul_le_mul_of_nonneg_right p.2 hB))

/-- Rank at cut t lies between the two endpoint constraints, with rank
growing by at most one per position. Use counts without their zero vectors. -/
def initial (R e x : ℤ) (X : ℝ) : Prop :=
  X ≤ w (e + x + R) ∧ X ≤ w (e + max x R)

theorem dependencies {R t ρ r : ℤ} (left : min t (ρ-R) ≤ r)
    (right : min (t-R) ρ ≤ r) :
    initial R 0 (t-ρ) (w (t-r) - 1) := by
  constructor
  · by_cases h : t ≤ r
    · have h1 : w (t-r) ≤ 1 := by simpa [w] using w_mono (sub_nonpos.mpr h)
      linarith [w_pos (0 + (t-ρ) + R)]
    · exact (sub_le_self _ zero_le_one).trans (w_mono (by omega))
  · exact (sub_le_self _ zero_le_one).trans (w_mono (by omega))

theorem kernel {R t ρ δ r : ℤ} (hδ : 0 ≤ δ) (left : min t (ρ-R) ≤ r)
    (right : min (t-R+δ) (ρ+δ) ≤ r) :
    initial R δ (ρ-t) (w (ρ+δ-r) - 1) := by
  constructor
  · by_cases h : ρ+δ ≤ r
    · have h1 : w (ρ+δ-r) ≤ 1 := by simpa [w] using w_mono (sub_nonpos.mpr h)
      linarith [w_pos (δ + (ρ-t) + R)]
    · exact (sub_le_self _ zero_le_one).trans (w_mono (by omega))
  · exact (sub_le_self _ zero_le_one).trans (w_mono (by omega))


noncomputable def envelope (R e x : ℤ) := w (e+x-R) + (w (e+x) + w (e-R))

theorem endpoint {R e x : ℤ} {X : ℝ} (h : X ≤ w (e+x)) :
    X ≤ envelope R e x := by
  unfold envelope
  linarith [w_pos (e+x-R), w_pos (e-R)]

theorem midpoint {R e x : ℤ} {A B Y : ℝ}
    (ha : initial R e (x-2*R) A) (hb : initial R e (x+2*R) B)
    (hm : Y ≤ A + w (-(2*R)) * B) :
    Y ≤ envelope R e x := by
  apply hm.trans
  unfold envelope
  apply add_le_add (ha.1.trans (w_mono (by omega)))
  apply (mul_le_mul_of_nonneg_left hb.2 (w_pos _).le).trans
  rw [w_mul]
  by_cases h : -R ≤ x
  · exact (w_mono (by omega : -(2*R) + (e + max (x+2*R) R) ≤ e+x)).trans
      (le_add_of_nonneg_right (w_pos _).le)
  · exact (w_mono (by omega : -(2*R) + (e + max (x+2*R) R) ≤ e-R)).trans
      (le_add_of_nonneg_left (w_pos _).le)

theorem rescale (R e x a : ℤ) :
    envelope R e x = (w (e+a-R) + w (e+a)) * w (x-a) + w (e-R) := by
  rw [add_mul, w_mul, w_mul, show e+a-R+(x-a) = e+x-R by omega,
      show e+a+(x-a) = e+x by omega]
  unfold envelope
  ring

/-- Apply to expected counts at the neighboring endpoints and the
expected count at x. For kernels the endpoints are in reversed order.
This exact affine bound does not accumulate a loss over further stages. -/
theorem shifted {R e x a b : ℤ} {A B Y : ℝ}
    (ha : a ≤ x) (hb : x ≤ b) (hab : a < b)
    (left : A ≤ envelope R e a) (right : B ≤ envelope R e b)
    (hm : Y ≤ A + (w (x-a) - 1) / (w (b-a) - 1) * (B - A)) :
    Y ≤ envelope R e x := by
  have h : (1 : ℝ) < w (b-a) := by
    apply lt_of_lt_of_le _ (w_mono (show 1 ≤ b-a by omega))
    norm_num [w]
  have hh : 0 < w (b-a) - 1 := by linarith
  have h1 : 1 ≤ w (x-a) := by simpa [w] using w_mono (show 0 ≤ x-a by omega)
  have h2 := w_mono (show x-a ≤ b-a by omega)
  let t := (w (x-a) - 1) / (w (b-a) - 1)
  have ht : 0 ≤ t := div_nonneg (by linarith) hh.le
  have hu : t ≤ 1 := (div_le_one hh).2 (by linarith)
  apply hm.trans
  calc
    _ = (1-t)*A + t*B := by unfold t; ring
    _ ≤ (1-t)*envelope R e a + t*envelope R e b :=
      add_le_add (mul_le_mul_of_nonneg_left left (sub_nonneg.mpr hu))
        (mul_le_mul_of_nonneg_left right ht)
    _ = envelope R e x := by
      rw [rescale R e b a, rescale R e x a]
      unfold t envelope
      field_simp
      ring

#print axioms mix
#print axioms dependencies
#print axioms kernel
#print axioms endpoint
#print axioms midpoint
#print axioms shifted
end NestedRanks
