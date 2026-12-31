import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Module
import Mathlib.Tactic.Positivity

namespace RankTransfer
open Finset

/-- If each small ray is a nonnegative combination of the image rows
    and these have nonnegative decompositions, at least one image is
    strictly positive in the specified coordinate and has no other term.
    Here the exposing functional supplies the zero off that ray. -/
theorem positiveRay {I J : Type} [Fintype I] [Fintype J]
    (x : I) (a : J → ℝ) (m : J → I → ℝ) (gap : I → ℝ)
    (ha : ∀ j, 0 ≤ a j) (hm : ∀ j i, 0 ≤ m j i)
    (hx : gap x = 0) (hs : ∀ i, i ≠ x → 0 < gap i)
    (height : ∑ j, a j * (∑ i, m j i) = 1)
    (wall : ∑ j, a j * (∑ i, m j i * gap i) = 0) :
    ∃ j, 0 < m j x ∧ ∀ i, i ≠ x → m j i = 0 := by
  classical
  have nonneg (i : I) : 0 ≤ gap i := by
    by_cases hi : i = x
    · rw [hi, hx]
    exact (hs i hi).le
  have zero := (sum_eq_zero_iff_of_nonneg
      (fun j _ => mul_nonneg (ha j) (sum_nonneg fun i _ =>
        mul_nonneg (hm j i) (nonneg i)))).mp wall
  have pos : ∃ j, 0 < a j * (∑ i, m j i) := by
    by_contra! h
    have h' : ∑ j, a j * (∑ i, m j i) ≤ 0 := sum_nonpos (fun j _ => h j)
    linarith
  obtain ⟨j, hjp⟩ := pos
  have hj := mem_univ j
  have haj : 0 < a j := pos_of_mul_pos_left hjp (sum_nonneg fun i _ => hm j i)
  have hsj := (mul_eq_zero.mp (zero j hj)).resolve_left haj.ne'
  have off (i : I) (hi : i ≠ x) : m j i = 0 := by
    have h := (sum_eq_zero_iff_of_nonneg
      (fun b _ => mul_nonneg (hm j b) (nonneg b))).mp hsj i (mem_univ i)
    exact (mul_eq_zero.mp h).resolve_right (hs i hi).ne'
  refine ⟨j, ?_, off⟩
  rw [sum_eq_single_of_mem x (mem_univ x) (fun i _ hi => off i hi)] at hjp
  exact pos_of_mul_pos_right hjp (ha j)

/-- A nontrivial old edge in the prescribed direction survives in height. -/
theorem survives {d t : ℝ} (hd : d ≠ 0) (ht : 0 < t) : d*t ≠ 0 :=
  mul_ne_zero hd ht.ne'

variable {V : Type} [AddCommGroup V] [Module ℝ V]

/-- Glue two linear extensions that agree on the codimension-two link. -/
theorem glue (p q x y : V) (a b : ℝ) (h : p - q = a • x + b • y) :
    ∃ z : V, p - z = a • x ∧ q - z = (-b) • y := by
  refine ⟨p - a • x, by module, ?_⟩
  rw [show q = p - (a • x + b • y) by rw [← h]; module]
  module

/-- A third linear extension agrees with the common extension modulo
    its own normal, using both links and independence of three normals. -/
theorem third (p z x y t : V) (a b c d : ℝ)
    (ind : ∀ i j k : ℝ, i • x + j • y + k • t = 0 → i = 0)
    (h : p - z = a • x + b • t) (h' : p - z = c • y + d • t) :
    p - z = b • t := by
  have eq : a • x + (-c) • y + (b-d) • t = 0 := by
    calc
      _ = (a • x + b • t) - (c • y + d • t) := by module
      _ = 0 := by rw [← h, ← h', sub_self]
  rw [h, ind a (-c) (b-d) eq, zero_smul, zero_add]

theorem anchor (f : V →ₗ[ℝ] ℝ) (u v e : V) (he : u + v = e) :
    f u + f v = f e := by rw [← map_add, he]

#print axioms positiveRay
#print axioms survives
#print axioms glue
#print axioms third
#print axioms anchor
end RankTransfer
