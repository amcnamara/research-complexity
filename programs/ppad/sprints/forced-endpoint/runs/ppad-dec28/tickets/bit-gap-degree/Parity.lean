import Mathlib.Data.Nat.Choose.Lucas
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.IntervalCases

/- Two parity tests on promised pairs of residual vote counts at one population.
   The reduction from arbitrary labelled indicators is in profiles.md. -/
namespace GapDegree

abbrev F := ZMod 2

def test (m : ℕ) (f : ℕ → ℕ → F) : F :=
  if m = 2 then f 0 0 + f 1 0 + f 0 1 + f 2 1 + f 1 2 + f 2 2
  else f 1 0 + f 0 1 + f 2 0 + f 0 2 + f 1 1 + f 3 2 + f 2 3 + f 3 3

def col (q i j x y : ℕ) : F :=
  ((x*q).choose i : F) * ((y*q).choose j : F)

lemma step (n i : ℕ) :
    ((n*2).choose i : F) = if i % 2 = 0 then (n.choose (i/2) : F) else 0 := by
  have h := Choose.choose_modEq_choose_mod_mul_choose_div_nat (n := n*2) (k := i) (p := 2)
  have h' := (ZMod.natCast_eq_natCast_iff _ _ _).mpr h
  rw [h', Nat.cast_mul, Nat.mul_mod_left, Nat.mul_div_cancel _ (by decide : 0 < 2)]
  by_cases e : i%2 = 0
  · simp [e]
  · simp [e, show i%2=1 by omega]

theorem kill {m : ℕ} (hm : m = 2 ∨ m = 3) (b i j : ℕ)
    (deg : i+j < (m+1)*2^b) :
    test m (col (2^b) i j) = 0 := by
  induction b generalizing i j with
  | zero =>
    rcases hm with rfl|rfl
    · have : i ≤ 2 := by omega
      have : j ≤ 2 := by omega
      interval_cases i <;> interval_cases j <;> first | omega | decide
    · have : i ≤ 3 := by omega
      have : j ≤ 3 := by omega
      interval_cases i <;> interval_cases j <;> first | omega | decide
  | succ b ih =>
    rw [pow_succ, ← Nat.mul_assoc] at deg
    by_cases ei : i%2 = 0
    · by_cases ej : j%2 = 0
      · have eq : col (2^(b+1)) i j = col (2^b) (i/2) (j/2) := by
          funext x y
          simp only [col, pow_succ, ← Nat.mul_assoc, step, ei, ej, if_true]
        rw [eq]
        exact ih _ _ (by omega)
      · have hz : col (2^(b+1)) i j = fun _ _ => 0 := by
          funext x y
          simp only [col, pow_succ, ← Nat.mul_assoc, step, ej, if_false, mul_zero]
        rw [hz]
        simp [test]
    · have hz : col (2^(b+1)) i j = fun _ _ => 0 := by
        funext x y
        simp only [col, pow_succ, ← Nat.mul_assoc, step, ei, if_false, zero_mul]
      rw [hz]
      simp [test]


def fits (m q : ℕ) (g : ℕ → ℕ → F) : Prop :=
  ∀ x y, x ≤ m → y ≤ m →
    (3*((x+y)*q) ≤ 2*(m*q)+1 → g x y = 0) ∧
    (4*(m*q)+2 ≤ 3*((x+y)*q) → g x y = 1)

theorem pairing {m q : ℕ} (size : (m = 2 ∧ 2 ≤ q) ∨ (m = 3 ∧ 1 ≤ q))
    {g : ℕ → ℕ → F} (ok : fits m q g) : test m g = 1 := by
  rcases size with ⟨rfl,h⟩|⟨rfl,h⟩
  · simp only [test, if_true]
    rw [(ok 0 0 (by decide) (by decide)).1 (by omega),
        (ok 1 0 (by decide) (by decide)).1 (by omega),
        (ok 0 1 (by decide) (by decide)).1 (by omega),
        (ok 2 1 (by decide) (by decide)).2 (by omega),
        (ok 1 2 (by decide) (by decide)).2 (by omega),
        (ok 2 2 (by decide) (by decide)).2 (by omega)]
    decide
  · simp only [test, show ¬(3:ℕ)=2 by decide, if_false]
    rw [(ok 1 0 (by decide) (by decide)).1 (by omega),
        (ok 0 1 (by decide) (by decide)).1 (by omega),
        (ok 2 0 (by decide) (by decide)).1 (by omega),
        (ok 0 2 (by decide) (by decide)).1 (by omega),
        (ok 1 1 (by decide) (by decide)).1 (by omega),
        (ok 3 2 (by decide) (by decide)).2 (by omega),
        (ok 2 3 (by decide) (by decide)).2 (by omega),
        (ok 3 3 (by decide) (by decide)).2 (by omega)]
    decide

theorem obstruction {m b : ℕ} (size : (m = 2 ∧ 2 ≤ 2^b) ∨ (m = 3 ∧ 1 ≤ 2^b))
    (S : Finset (ℕ × ℕ)) (c : ℕ × ℕ → F)
    (deg : ∀ z ∈ S, z.1+z.2 < (m+1)*2^b) :
    ¬ fits m (2^b) (fun x y => ∑ z ∈ S, c z * col (2^b) z.1 z.2 x y) := by
  intro h
  have hm : m=2 ∨ m=3 := by omega
  have eq := pairing size h
  have hz : (∑ z ∈ S, c z * test m (col (2^b) z.1 z.2)) = 0 :=
    Finset.sum_eq_zero fun z hz => by rw [kill hm b _ _ (deg z hz), mul_zero]
  rcases hm with rfl|rfl <;>
    simp only [test, ↓reduceIte, show ¬ (3:ℕ) = 2 by decide, mul_add,
      Finset.sum_add_distrib] at eq hz <;> rw [eq] at hz <;> exact one_ne_zero hz

#print axioms kill
#print axioms pairing
#print axioms obstruction
end GapDegree
