import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Finset.Card

namespace Filtered

/-- Realize the exact two-column-class split of (9). r and s count
the remaining capacities, respectively (k-1)h and (k-1)l. -/
theorem split (d h l p u r s q : ℕ)
    (big : 24 ≤ d) (room : h + l ≤ 93*d)
    (card : q ≤ h+l) (seen : 48*d ≤ q + 1) (old : h+l ≤ q + (27*d+1))
    (small : l ≤ 45*d+1) (lo : h ≤ p)
    (miss : p + (32*d-2) ≤ r+h)
    (lowCapacity : u ≤ s+l) (gain : q ≤ u+h) :
    ∃ a b : ℕ, a+b = q ∧ a ≤ h ∧ b ≤ l ∧ a ≤ p ∧ b ≤ u ∧
      p-a ≤ r ∧ u-b ≤ s := by
  have low : (p-r)+(u-s) ≤ q := by omega
  have high : q ≤ h+min u l := by omega
  refine ⟨min h (q-(u-s)), q-min h (q-(u-s)), ?_⟩
  omega

/-- Unit-capacity positions give a simple incidence rectangle. -/
theorem rectangle (rows cols want : ℕ) (fit : want ≤ rows*cols) :
    ∃ A : Finset (Fin rows × Fin cols), A.card = want := by
  have bound : want ≤ (Finset.univ : Finset (Fin rows × Fin cols)).card := by
    simpa using fit
  obtain ⟨A, _, ha⟩ := Finset.exists_subset_card_eq bound
  exact ⟨A, ha⟩

/-- The lower estimate for incidences from low columns, separately
for the three choices of candidate set. -/
theorem supplies (d W m P q h : ℕ) (large : 24 ≤ d) (time : 16*m ≤ d)
    (width : 3*d+2 ≤ 2*W) (len : 3*W ≤ 5*d+3)
    (byMain : q ≤ h+2*d+8*W) (byHelper : q ≤ h+2*d+P) :
    (q ≤ h+P+(4*W-24*m)) ∧
    ((12*d ≤ P+24*m ∨ 4*d ≤ P+24*m ∨ W ≤ P+3*m) → q ≤ h+6*P) ∧
    (q ≤ h+(16*d-24*m)+4*(d-1-3*m)) := by omega

/-- From the helper deficits in (10) to the hypothesis of cap_low.
S is the sum of internal degrees in the low class. -/
theorem budget (d D l z S : ℕ) (large : 24 ≤ d)
    (size : l+1 ≤ D) (cap : D ≤ 93*d) (low : z ≤ l)
    (density : S+16*d*(16*d-1) ≤ (l-1)*z) :
    S ≤ z*(D-10) := by
  have a : 60 ≤ 16*d-1 := by omega
  have b := Nat.mul_le_mul_left (16*d) a
  have c : 9*z ≤ 16*d*(16*d-1) := by omega
  have e : l-1 ≤ (D-10)+9 := by omega
  nlinarith [Nat.mul_le_mul_right z e]

/-- The cumulative triangular adjacency after all previous blocks and
the first m units in the current one. Offsets are ordinary integers. -/
theorem triangle (a m total x y : ℕ) (hx : x < m) (hm : m ≤ total) :
    (y+a < x ∨ (∃ c < a, x < total ∧ x+c = y+a) ∨
      (x < m ∧ x+a = y+a)) ↔ y ≤ x := by
  constructor
  · rintro (h|⟨c, h, _, w⟩|⟨_, w⟩) <;> omega
  intro h
  by_cases neg : y+a < x
  · exact Or.inl neg
  by_cases eq : y = x
  · exact Or.inr (Or.inr ⟨hx, by omega⟩)
  exact Or.inr (Or.inl ⟨y+a-x, by omega, by omega, by omega⟩)

/-- Twice (3) and twice the active variable edge counts (2),(4). -/
theorem equalities (a b m : ℤ) :
    let k := 3*m
    4*a*b+(a+1)*a+(b+1)*b+a*(a-1)+b*(b-1) = 2*(a+b)^2 ∧
    40*k^2+2*k*(2*k-1) = 2*(198*m^2-3*m) ∧
    30*m*(m-1)+342*m^2+24*m*(m+1) = 2*(198*m^2-3*m) := by
  dsimp
  constructor
  · ring
  constructor <;> ring

/-- In (5) substitute d = 4u and clear denominators. -/
theorem bank (u : ℤ) :
    let d := 4*u
    let W := d+1+2*u
    let twiceE := (66*d-2)*(66*d-3) +
      8*(2*(50*d-2)*W+W*(W-1)-d*(d-1)-2*(d+u)*(1+u))+8*W^2
    let twiceF := twiceE-64*d*(64*d-1)-3072*d*u-54*u*(u-1)-342*u^2
    4*twiceF = 2761*d^2+2094*d-72 ∧
    8*(14*d+6-30*u)*(64*d-1)-4*twiceF = 567*d^2+926*d+24 := by
  dsimp
  constructor <;> ring

#print axioms split
#print axioms rectangle
#print axioms supplies
#print axioms budget
#print axioms triangle
#print axioms equalities
#print axioms bank

end Filtered
