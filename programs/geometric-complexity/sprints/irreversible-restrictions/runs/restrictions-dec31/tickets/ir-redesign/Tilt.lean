import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace IrRedesign
noncomputable section

structure Stage where
  t : ℝ
  d : ℝ
  ht : 1 < t
  hd : 0 < d

def step (g : Stage) (y x : ℝ) : ℝ := max (g.t * x) (x - (g.t - 1) * g.d * y)

def run (l : List Stage) (y x : ℝ) : ℝ := l.foldl (fun z g => step g y z) x

def gain : List Stage → ℝ
  | [] => 1
  | g :: l => g.t * gain l

theorem one_le_gain (l : List Stage) : 1 ≤ gain l := by
  induction l with
  | nil => exact le_rfl
  | cons g l h =>
    change 1 ≤ g.t * gain l
    exact one_le_mul_of_one_le_of_one_le g.ht.le h

theorem nonempty_gain {l : List Stage} (hl : l ≠ []) : 1 < gain l := by
  cases l with
  | nil => contradiction
  | cons g l =>
    change 1 < g.t * gain l
    exact g.ht.trans_le (le_mul_of_one_le_right (by linarith [g.ht]) (one_le_gain l))

theorem nonnegative_run (l : List Stage) {y x : ℝ} (hy : 0 ≤ y) (hx : 0 ≤ x) :
    run l y x = gain l * x := by
  induction l generalizing x with
  | nil => simp [run, gain]
  | cons g l ih =>
    have small : x - (g.t - 1) * g.d * y ≤ g.t * x := by
      apply le_trans (sub_le_self _ (mul_nonneg (mul_nonneg (sub_nonneg.mpr g.ht.le) g.hd.le) hy))
      exact le_mul_of_one_le_left hx g.ht.le
    change run l y (max (g.t * x) (x - (g.t - 1) * g.d * y)) = (g.t * gain l) * x
    rw [max_eq_left small, ih (mul_nonneg (by linarith [g.ht]) hx), ← mul_assoc, mul_comm (gain l)]

theorem nonpositive_run (l : List Stage) {y x : ℝ} (hy : 0 ≤ y) (hx : x ≤ 0) :
    run l y x ≤ x ∧ (y = 0 → run l y x = x) := by
  induction l generalizing x with
  | nil => exact ⟨le_rfl, fun _ => rfl⟩
  | cons g l ih =>
    have tm : g.t * x ≤ x := by nlinarith [g.ht]
    have sm : step g y x ≤ x :=
      max_le tm (sub_le_self _ (mul_nonneg (mul_nonneg (sub_nonneg.mpr g.ht.le) g.hd.le) hy))
    have hh := ih (sm.trans hx)
    change run l y (step g y x) ≤ x ∧ (y = 0 → run l y (step g y x) = x)
    refine ⟨hh.1.trans sm, fun e => ?_⟩
    rw [hh.2 e]
    simpa [step, e] using tm

def splice (l : List Stage) (s a b c : ℝ) :=
  let e := max a c
  max (a + (run l (e-a) (b-a) - (b-a)) / (gain l - 1)) (c + s * (c-e))

/-- The extra changes of slope are invisible at the scalar output. -/
theorem splice_eq {l : List Stage} (hl : l ≠ []) {s : ℝ} (hs : 0 < s) (a b c : ℝ) :
    splice l s a b c = max (max a b) c := by
  have h : 0 < gain l - 1 := sub_pos.mpr (nonempty_gain hl)
  have hy : 0 ≤ max a c - a := sub_nonneg.mpr (le_max_left _ _)
  have bound : c + s * (c - max a c) ≤ c :=
    add_le_of_nonpos_right (mul_nonpos_of_nonneg_of_nonpos hs.le
      (sub_nonpos.mpr (le_max_right _ _)))
  unfold splice
  dsimp only
  rcases le_total a b with hab | hba
  · rw [nonnegative_run l hy (sub_nonneg.mpr hab), max_eq_right hab]
    have eq : a + (gain l * (b - a) - (b - a)) / (gain l - 1) = b := by
      field_simp
      ring
    rw [eq]
    rcases le_total a c with hac | hca
    · simp [max_eq_right hac]
    · rw [max_eq_left (bound.trans (hca.trans hab)), max_eq_left (hca.trans hab)]
  · have hx := nonpositive_run l hy (sub_nonpos.mpr hba)
    rw [max_eq_left hba]
    rcases le_total a c with hac | hca
    · have le : a + (run l (max a c - a) (b-a) - (b-a)) / (gain l - 1) ≤ c :=
        (add_le_of_nonpos_right
          (div_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr hx.1) h.le)).trans hac
      have eq : c + s * (c - max a c) = c := by simp [max_eq_right hac]
      rw [eq, max_eq_right le, max_eq_right hac]
    · rw [hx.2 (by rw [max_eq_left hca, sub_self]), sub_self, zero_div, add_zero,
        max_eq_left (bound.trans hca), max_eq_left hca]

#print axioms splice_eq
end
end IrRedesign
