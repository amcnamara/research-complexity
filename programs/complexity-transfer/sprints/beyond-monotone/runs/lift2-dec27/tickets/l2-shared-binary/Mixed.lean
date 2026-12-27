import Mathlib.Algebra.BigOperators.Field
import Mathlib.Tactic.Ring

/-! Double changes handle either order of the two private inputs.
Use K = ZMod 2 in the application. -/
namespace SharedWitness
open Finset
variable {E X Y K : Type} [Field K]

def change (d : X → Y → K) (x x₀ : X) (y y₀ : Y) :=
  d x y - d x₀ y - (d x y₀ - d x₀ y₀)

def host (W : Finset E) (s : X → E → K) (b : Y → E → K) (a : Y → K)
    (x : X) (y : Y) := a y + ∑ h ∈ W, s x h * b y h

theorem separateRow (W : Finset E) (s : X → E → K) (b : Y → E → K) (a : Y → K)
    (x x₀ : X) (y y₀ : Y) :
    change (host W s b a) x x₀ y y₀ =
      ∑ h ∈ W, (s x h - s x₀ h) * (b y h - b y₀ h) := by
  simp only [host, change, add_sub_add_left_eq_sub, sub_mul, mul_sub, sum_sub_distrib]

theorem separateColumn (W : Finset E) (s : Y → E → K) (b : X → E → K) (a : X → K)
    (x x₀ : X) (y y₀ : Y) :
    change (fun u v => host W s b a v u) x x₀ y y₀ =
      ∑ h ∈ W, (b x h - b x₀ h) * (s y h - s y₀ h) := by
  rw [show change (fun u v => host W s b a v u) x x₀ y y₀ =
      change (host W s b a) y y₀ x x₀ by unfold change; ring, separateRow]
  exact sum_congr rfl fun h _ => mul_comm _ _

variable {V : Type} [DecidableEq V] [Fintype V]

theorem idlePoint (m : V → K) (F : Finset V) (v : V) (hv : v ∈ F)
    (zero : ∀ w, w ∉ F → m w = 0) (total : ∑ w, m w = 0) :
    m v = - ∑ w ∈ F.erase v, m w := by
  have h : ∑ w ∈ F, m w = 0 :=
    (sum_subset (subset_univ F) (fun w _ hw => zero w hw)).trans total
  rw [← add_sum_erase F m hv] at h
  exact eq_neg_of_add_eq_zero_left h

#print axioms separateRow
#print axioms separateColumn
#print axioms idlePoint
end SharedWitness
