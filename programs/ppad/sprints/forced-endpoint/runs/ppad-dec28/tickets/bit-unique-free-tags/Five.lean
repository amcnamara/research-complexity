import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/-! Integral obstruction on five addresses. No equation is imposed on
totals on pairs or singletons. The empty input has no projected words. -/
namespace ThreePairs
variable {V : Type}

def boundary (one : V → ℤ) (two : V → V → ℤ) (a b c : V) : ℤ :=
  two a b + two a c + two b c - one a - one b - one c

-- An equality to 1 here would be the prediction from zero third difference.
theorem five (one : V → ℤ) (two : V → V → ℤ) (a b c d e : V) :
    let h := boundary one two
    ¬ (h a b c = 1 ∧ h a b d = 1 ∧ h a b e = 1 ∧ h a c d = 1 ∧
       h a c e = 1 ∧ h a d e = 1 ∧ h b c d = 1 ∧ h b c e = 1 ∧
       h b d e = 1 ∧ h c d e = 1) := by
  dsimp only [boundary]
  rintro ⟨h₁,h₂,h₃,h₄,h₅,h₆,h₇,h₈,h₉,h₁₀⟩
  let v := two a b + two a c + two a d + two a e + two b c + two b d +
      two b e + two c d + two c e + two d e -
      2 * (one a + one b + one c + one d + one e)
  have impossible : 3 * v = 10 := by
    unfold v
    omega
  omega

def delta (f : Bool → Bool → ℤ) :=
  f true true - f true false - f false true + f false false

-- x sees y,z. The other two anchors use the order x,z and x,y.
theorem decompose (x y z : Bool → Bool → ℤ) :
    x true true + y true true + z true true -
    ((x true false + y true false) + (x false true + z true false) +
      (y false true + z false true) - x false false - y false false - z false false) =
    delta x + delta y + delta z := by
  unfold delta
  ring

theorem leaf_needed {L : Type} (s : Finset L) (leaf : L → Bool → Bool → ℤ)
    (h : delta (fun u v => ∑ l ∈ s, leaf l u v) ≠ 0) :
    ∃ l ∈ s, delta (leaf l) ≠ 0 := by
  by_contra! none
  apply h
  unfold delta
  rw [← Finset.sum_sub_distrib, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
  exact Finset.sum_eq_zero (fun l hl => none l hl)

theorem both_queried (f : Bool → Bool → ℤ) (h : delta f ≠ 0) :
    (∃ b, f false b ≠ f true b) ∧ (∃ a, f a false ≠ f a true) := by
  unfold delta at h
  constructor
  · by_contra! same
    rw [same true, same false] at h
    omega
  · by_contra! same
    rw [same true, same false] at h
    omega

-- First in a block order. Only the cases 0,1,2 require a target.
theorem first_block (earlier pairs : ℕ) (small : earlier ≤ 2)
    (pair_count : 2 * pairs = earlier * (earlier - 1)) :
    1 - (earlier : ℤ) + pairs = if earlier = 0 then 1 else 0 := by
  have cases' : earlier = 0 ∨ earlier = 1 ∨ earlier = 2 := by omega
  rcases cases' with h | h | h <;> subst earlier <;> simp at * <;> omega

#print axioms five
#print axioms decompose
#print axioms leaf_needed
#print axioms both_queried
#print axioms first_block
end ThreePairs
