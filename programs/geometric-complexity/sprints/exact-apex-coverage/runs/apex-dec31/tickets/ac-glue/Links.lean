import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ApexGlue

/-- On the face opposite a fixed positive slot, both coefficients of
    a slope are nonnegative after reflection. Mixing the boundary rays
    traps the entire exposed face in the rectangle between the intercepts. -/
theorem inBox {a b x z m n : ℝ} (ha : 0 < a) (hb : 0 < b)
    (hx : 0 ≤ x) (hz : 0 ≤ z)
    (h₁ : a*x+b*z ≤ a*m) (h₂ : a*x+b*z ≤ b*n) :
    x ≤ m ∧ z ≤ n := by
  exact ⟨le_of_mul_le_mul_left (by linarith [mul_nonneg hb.le hz]) ha,
         le_of_mul_le_mul_left (by linarith [mul_nonneg ha.le hx]) hb⟩

theorem shortEdge {M x y z t p q : ℝ}
    (hx : 0 ≤ x ∧ x ≤ M) (hy : 0 ≤ y ∧ y ≤ M)
    (hz : 0 ≤ z ∧ z ≤ M) (ht : 0 ≤ t ∧ t ≤ M)
    (hp : |p| ≤ 1) (hq : |q| ≤ 1) :
    |(x-y)*p+(z-t)*q| ≤ 2*M := by
  have small {a b c : ℝ} (ha : 0 ≤ a ∧ a ≤ M) (hb : 0 ≤ b ∧ b ≤ M)
      (hc : |c| ≤ 1) : |(a-b)*c| ≤ M := by
    rw [abs_mul]
    exact le_trans (mul_le_mul_of_nonneg_left hc (abs_nonneg _))
      (by rw [mul_one, abs_le]; constructor <;> linarith)
  linarith [abs_add_le ((x-y)*p) ((z-t)*q), small hx hy hp, small hz ht hq]

/-- Three affine germs with strictly increasing directional rates cannot
    be separated by just one possible cut. At an interior germ even a
    putative cut through the sample leaves the two adjacent rates equal. -/
theorem threeRates {l c r t a b s : ℝ} (low : l < c) (high : c < r)
    (ha : a < b) (hb : b < s) (rate : ℝ → ℝ → Prop)
    (left : rate a l) (mid : rate b c) (right : rate s r)
    (piece : ∀ x y m n, rate x m → rate y n → x < y → (y ≤ t ∨ t ≤ x) → m = n) :
    False := by
  rcases le_total b t with hl|hr
  · exact (ne_of_lt low) (piece a b l c left mid ha (Or.inl hl))
  · exact (ne_of_lt high) (piece b s c r mid right hb (Or.inr hr))

/-- If the positive slot is affine and the negative slot convex then
    zero slack at the midpoint precludes a strict positive slack nearby. -/
theorem needBend {pl pc pr nl nc nr : ℝ} (aff : pl+pr = 2*pc)
    (cvx : 2*nc ≤ nl+nr) (tie : pc = nc)
    (left : nl ≤ pl) (right : nr < pr) : False := by linarith

/-- A projected height keeps exactly the coefficient on the word
    in the subcube. Its coefficient cannot vanish if the edge is
    nonzero and the direction of the anchor is protected. -/
theorem projection {a b : ℝ} (avoid : b = 0 → a = 0)
    (edge : a ≠ 0 ∨ b ≠ 0) : a*0+b*1 ≠ 0 := by
  intro h
  have hz : b = 0 := by linarith
  exact edge.elim (fun n => n (avoid hz)) (fun n => n hz)

/-- A common set of priced gates precludes counting both occurrences
    of each shared gate as distinct physical work. -/
theorem overlap {ι : Type} [DecidableEq ι] (A B C : Finset ι)
    (left : C ⊆ A) (right : C ⊆ B) {L : ℕ} (covers : L ≤ C.card) :
    (A ∪ B).card + L ≤ A.card + B.card := by
  have both : C ⊆ A ∩ B := fun _ hi => Finset.mem_inter.mpr ⟨left hi, right hi⟩
  have card := Finset.card_le_card both
  have eq := Finset.card_union_add_card_inter A B
  omega

#print axioms inBox
#print axioms shortEdge
#print axioms threeRates
#print axioms needBend
#print axioms projection
#print axioms overlap

end ApexGlue
