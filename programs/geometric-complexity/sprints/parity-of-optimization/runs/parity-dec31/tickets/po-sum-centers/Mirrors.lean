import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Module.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/- Fixed two-coordinate fan. The only event needed is a nontrivial
   equality, which must occur on every bounded integral ray. -/
namespace TwoCoordinate
open Finset

def mirrors : ℕ → ℤ → ℤ → ℤ
  | 0, a, _ => a
  | n+1, a, b => mirrors n |a-2^n*b| b

theorem rangeMirrors (n : ℕ) (a b : ℤ) (ha : 0 ≤ a) (hab : a ≤ 2^n*b) :
    0 ≤ mirrors n a b ∧ mirrors n a b ≤ b := by
  induction n generalizing a with
  | zero => simpa [mirrors] using And.intro ha hab
  | succ n ih =>
    rw [mirrors]
    apply ih _ (abs_nonneg _)
    rw [pow_succ] at hab
    rw [abs_le]
    constructor <;> linarith

def block (B : ℕ) (a b : ℤ) := min (mirrors B a b) (b-mirrors B a b)

theorem half (B : ℕ) (a b : ℤ) (ha : 0 ≤ a) (bound : a ≤ 2^B) (hb : 0 < b) :
    0 ≤ block B a b ∧ 2 * block B a b ≤ b := by
  have hab : a ≤ 2^B*b := bound.trans (by
    simpa only [mul_one] using mul_le_mul_of_nonneg_left (show 1 ≤ b by omega)
      (show (0:ℤ) ≤ 2^B by positivity))
  obtain ⟨l,r⟩ := rangeMirrors B a b ha hab
  refine ⟨le_min l (sub_nonneg.mpr r), ?_⟩
  unfold block
  rcases le_total (mirrors B a b) (b-mirrors B a b) with h|h
  · rw [min_eq_left h]
    linarith
  · rw [min_eq_right h]
    linarith

/-- Either an input is zero or one of the first B+1 monitored pairs
    has a zero coordinate. -/
theorem event (B : ℕ) (u : ℕ → ℤ)
    (a : 0 < u 0) (b : 0 < u 1)
    (aa : u 0 ≤ 2^B) (bb : u 1 ≤ 2^B)
    (step : ∀ j, u (j+2) = block B (u j) (u (j+1))) :
    ∃ j ≤ B, u (j+2) = 0 := by
  by_contra! nz
  have control : ∀ j ≤ B+1, 0 < u j ∧ u j ≤ 2^B ∧
      0 < u (j+1) ∧ u (j+1) ≤ 2^B ∧ 2^j*u (j+1) ≤ 2^B := by
    intro j
    induction j with
    | zero =>
      intro _
      exact ⟨a,aa,b,bb,by simpa using bb⟩
    | succ j ih =>
      intro hj
      obtain ⟨ap,ab,bp,bnd,mag⟩ := ih (by omega)
      have h := half B (u j) (u (j+1)) ap.le ab bp
      rw [← step] at h
      have positive := nz j (by omega)
      have pu : 0 < u (j+2) := by omega
      have bu : u (j+2) ≤ 2^B := by omega
      refine ⟨bp,bnd,pu,bu,?_⟩
      rw [pow_succ,mul_assoc]
      exact (mul_le_mul_of_nonneg_left h.2 (by positivity)).trans mag
  obtain ⟨_,_,hp,_,le⟩ := control (B+1) le_rfl
  have big := mul_le_mul_of_nonneg_left (show 1 ≤ u (B+1+1) by omega)
    (show (0:ℤ) ≤ 2^(B+1) by positivity)
  rw [mul_one,pow_succ] at big
  rw [pow_succ] at le
  have pos : (0:ℤ) < 2^B := by positivity
  linarith

def det (x y : ℤ × ℤ) := x.1*y.2 - x.2*y.1

def lin (a b : ℤ) (x y : ℤ × ℤ) := (a*x.1+b*y.1, a*x.2+b*y.2)

theorem shear (a b : ℤ) (x y : ℤ × ℤ) :
    det (lin a b x y) y = a * det x y := by
  unfold det lin
  dsimp
  ring

theorem swap (x y : ℤ × ℤ) : det y x = -det x y := by
  unfold det
  ring

theorem genuine (a b : ℤ) (x y : ℤ × ℤ) (ha : a ≠ 0) (d : det x y ≠ 0) :
    det (lin a b x y) y ≠ 0 ∧ lin a b x y ≠ (0,0) := by
  have h : det (lin a b x y) y ≠ 0 := by rw [shear]; exact mul_ne_zero ha d
  refine ⟨h,fun z => h ?_⟩
  rw [z]
  simp [det]

variable {I E : Type} [Fintype I] [AddCommGroup E] [Module ℝ E]

/-- Decomposition relative to a largest price coordinate. -/
theorem resolve (w h : I → ℝ) (f : I → E) (r : I) :
    (∑ i, h i • (f i - (w i / w r) • f r)) +
      ((∑ i, h i * w i) / w r) • f r = ∑ i, h i • f i := by
  simp only [smul_sub,smul_smul,div_eq_mul_inv,← mul_assoc,sum_sub_distrib,Finset.sum_mul,
    Finset.sum_smul,sub_add_cancel]

theorem remainder (w h : I → ℝ) (r : I) (nz : w r ≠ 0)
    (pivot : ∀ i, |w i| ≤ |w r|) (bits : ∀ i, |h i| ≤ 1) :
    |(∑ i, h i * w i) / w r| ≤ (Fintype.card I : ℝ) := by
  rw [abs_div,div_le_iff₀ (abs_pos.mpr nz)]
  calc
    _ ≤ ∑ i, |h i*w i| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ _i : I, |w r| := by
      apply sum_le_sum
      intro i _
      rw [abs_mul]
      simpa using mul_le_mul (bits i) (pivot i) (abs_nonneg _) (by norm_num)
    _ = _ := by simp

theorem chord (a b u v : ℝ) (hu : u ≠ 0) (hit : a*u+b*v = 0) :
    a = -(v/u)*b := by
  field_simp
  linarith

#print axioms rangeMirrors
#print axioms half
#print axioms event
#print axioms shear
#print axioms swap
#print axioms genuine
#print axioms resolve
#print axioms remainder
#print axioms chord

end TwoCoordinate
