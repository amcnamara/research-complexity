import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! The literal-cube dual after restricting each free row to two positions.
    The first bit denotes the forbidden singleton. -/
noncomputable section
namespace Pullback
abbrev Cell := Bool × Bool
abbrev Spec := Option Bool × Option Bool

def mask (s : Option Bool) (x : Bool) : ℝ :=
  match s with
  | none => 1
  | some b => if x = b then 1 else 0

def row (s : Spec) (z : Cell) : ℝ := mask s.1 z.1 * mask s.2 z.2

def cube : List Spec → List Cell → ℝ
  | [], _ => 1
  | _ :: _, [] => 0
  | s :: ss, z :: zs => row s z * cube ss zs

def test : ℕ → (List Cell → ℝ) → ℝ
  | 0, f => f []
  | n+1, f => test n (fun z => f ((false,false)::z)) +
      test n (fun z => f ((true,true)::z)) - test n (fun z => f ((true,false)::z))

def pos : ℕ → (List Cell → ℝ) → ℝ
  | 0, f => f []
  | n+1, f => pos n (fun z => f ((false,false)::z)) +
      pos n (fun z => f ((true,true)::z))

lemma scalar (n : ℕ) (a : ℝ) (f : List Cell → ℝ) :
    test n (fun z => a * f z) = a * test n f := by
  induction n generalizing f with
  | zero => rfl
  | succ n ih =>
    simp only [test, ih]
    ring

lemma subtract (n : ℕ) (f g : List Cell → ℝ) :
    test n (fun z => f z - g z) = test n f - test n g := by
  induction n generalizing f g with
  | zero => rfl
  | succ n ih =>
    simp only [test, ih]
    ring

lemma constant (n : ℕ) (a : ℝ) : test n (fun _ => a) = a := by
  induction n with
  | zero => rfl
  | succ n ih => rw [test, ih, add_sub_cancel_right]

lemma cellBound (s : Spec) :
    |row s (false,false) + row s (true,true) - row s (true,false)| ≤ 1 := by
  obtain ⟨a,b⟩ := s
  rcases a with _ | (_ | _) <;> rcases b with _ | (_ | _)
  all_goals norm_num [row, mask]

theorem cubeBound (ss : List Spec) : |test ss.length (cube ss)| ≤ 1 := by
  induction ss with
  | nil => simp [cube, test]
  | cons s ss ih =>
    simp only [List.length_cons, test, cube, scalar, ← add_mul, ← sub_mul, abs_mul]
    exact mul_le_one₀ (cellBound s) (abs_nonneg _) ih

lemma vanishes (n : ℕ) (f : List Cell → ℝ) (h : ∀ z, f z = 0) : test n f = 0 := by
  rw [show f = fun _ => 0 from funext h, constant]

theorem noSingleton (n : ℕ) (f : List Cell → ℝ)
    (h : ∀ z, (true,false) ∈ z → f z = 0) : test n f = pos n f := by
  induction n generalizing f with
  | zero => rfl
  | succ n ih =>
    rw [test, pos, vanishes n (fun z => f ((true,false)::z)) (by
      intro z
      exact h _ (List.mem_cons_self ..)), sub_zero]
    congr 1
    · exact ih _ fun z hz => h _ (List.mem_cons_of_mem _ hz)
    · exact ih _ fun z hz => h _ (List.mem_cons_of_mem _ hz)

theorem twoLevels (n : ℕ) (a b : ℝ) (f : List Cell → ℝ)
    (h : ∀ z, (true,false) ∈ z → f z = 0) :
    test n (fun z => a - b * f z) = a - b * pos n f := by
  rw [subtract n (fun _ => a) (fun z => b * f z), scalar, constant, noSingleton n f h]

theorem rowPrice (a v : ℝ) (h : v^2 = a*(1-a)) :
    a + 3/2 * v ≤ Real.sqrt 2 := by
  have hp : 0 ≤ Real.sqrt 2 := Real.sqrt_nonneg _
  have hs := Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)
  have ht : (a - 1/2 + 3/2*v)^2 ≤ 13/16 := by
    nlinarith [sq_nonneg (3/2*(a-1/2)-v)]
  have hu : 45/32 ≤ Real.sqrt 2 := by nlinarith
  nlinarith [sq_nonneg (a - 1/2 + 3/2*v - 29/32)]

#print axioms cubeBound
#print axioms noSingleton
#print axioms twoLevels
#print axioms rowPrice
end Pullback
