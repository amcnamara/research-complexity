import Exact

/-!
Exact is the published FeedbackExact file at 4715a565a10821401f82bd710a507757afc1e583.
See comparison.md for the pinned replay and rounding.md for the hand proofs.
"can j c" means a nonconstant j-input function of exact minimum size c exists.
For monotone_attainment the function must also be monotone.
-/
namespace TapeScale

theorem attainment (can : Nat → Nat → Prop)
    (one : ∀ i c, can i c → can (i+1) (c+1))
    (jump : ∀ i c, can i c → ∃ e, c+2 ≤ e ∧ e ≤ c+4 ∧ can (i+1) e)
    (pad : ∀ i j c, i ≤ j → can i c → can j c)
    (cost : Nat → Nat) (m n r u last : Nat)
    (enough : r + 2 ≤ 2 * (n-m)) (large : r ≤ u)
    (start : cost 0 ≤ u) (hard : u < cost last)
    (change : ∀ i < last, cost (i+1) ≤ cost i + r)
    (realize : ∀ i < last, 0 < cost i → can m (cost i)) :
    can n u := by
  obtain ⟨i, hi, below, close⟩ :=
    FeedbackExact.crossing cost u r last start hard change
  have pos : 0 < cost i := by omega
  obtain ⟨j, hj, hit⟩ := FeedbackExact.fill can one jump u (n-m) m (cost i)
    (realize i hi pos) below (by omega)
  exact pad j n u (by omega) hit

/-- For monotone witnesses only the exact unit increment is needed. -/
theorem monotone_attainment (can : Nat → Nat → Prop)
    (one : ∀ i c, can i c → can (i+1) (c+1))
    (pad : ∀ i j c, i ≤ j → can i c → can j c)
    (cost : Nat → Nat) (m n r u last : Nat)
    (enough : r ≤ n-m) (large : r ≤ u)
    (start : cost 0 ≤ u) (hard : u < cost last)
    (change : ∀ i < last, cost (i+1) ≤ cost i + r)
    (realize : ∀ i < last, 0 < cost i → can m (cost i)) :
    can n u := by
  obtain ⟨i, hi, below, close⟩ :=
    FeedbackExact.crossing cost u r last start hard change
  obtain ⟨j, hj, hit⟩ := FeedbackExact.unitSteps can one u (n-m) m (cost i)
    (realize i hi (by omega)) below (by omega)
  exact pad j n u (by omega) hit

theorem room (n : Nat) (h : 4 ≤ n) :
    (4 * (n-1) / 5) / 2 + 2 ≤ 2 * (n - (4 * (n-1) / 5)) ∧
    (2 * n / 3) / 2 ≤ n - (2 * n / 3) := by omega

/-- Integer bounds for m=127, n=160, u ≤ 2^107. -/
theorem count_example :
    127 + (2:Nat)^107 + 2 ≤ 2^108 ∧
    1 + 3 * ((2:Nat)^108)^2 ≤ 2^218 ∧
    108 + 218 * (2:Nat)^107 < 2^127 / 128 ∧
    63 + 2 ≤ 2 * (160 - 127) := by decide

/-- A finite cross-check of the small example using only integer powers. -/
theorem rounding_example :
    3^3 ≤ (2:Nat)^5 ∧ (2:Nat)^5 < 4^3 ∧ 2^(5/3) = (2:Nat) := by decide

#print axioms attainment
#print axioms monotone_attainment
#print axioms room
#print axioms count_example
#print axioms rounding_example
end TapeScale
