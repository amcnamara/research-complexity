import Mathlib.Algebra.Field.ZMod
import Mathlib.Data.Matrix.Rank
import Mathlib.Tactic

/- On the one-hot product, each observed zero is orthogonality of two
   binary slot labels. The unrestricted leaf is known only where they all hold. -/
namespace Dense
open Finset
open scoped Classical

abbrev F := ZMod 2
variable {p h D : ℕ} {X : Type} [Fintype X]
abbrev Word (p : ℕ) := Fin p → F
def dot (u v : Word p) : F := ∑ i, u i * v i

def extra (u : Word p) : Option (Fin p) → F
  | none => 1
  | some i => u i

theorem localTest (u v : Word p) :
    (∑ i, extra u i * extra v i) = 1 + dot u v := by
  simp [Fintype.sum_option, extra, dot, add_comm]

/-- The cost depends on the binary labels, rather than the number of raw
    sites in each slot bank. Directional slot labellings can be different. -/
theorem filterRank (a b : X → Fin h → Word p)
    (diag : ∀ x i, dot (a x i) (b x i) = 0)
    (u v : X → Fin D → F)
    (fits : ∀ x y, (∀ i, dot (a x i) (b y i) = 0) →
      ∑ j, u x j * v y j = if x = y then 1 else 0) :
    Fintype.card X ≤ (p+1)^h * D := by
  let I := Fin h → Option (Fin p)
  let L : Matrix X (I × Fin D) F :=
    Matrix.of fun x l => (∏ i, extra (a x i) (l.1 i)) * u x l.2
  let R : Matrix (I × Fin D) X F :=
    Matrix.of fun l y => (∏ i, extra (b y i) (l.1 i)) * v y l.2
  have eye : L * R = 1 := by
    ext x y
    have eq : (L * R) x y =
        (∏ i, (1 + dot (a x i) (b y i))) * (∑ j, u x j * v y j) := by
      simp_rw [← localTest]
      rw [Matrix.mul_apply, Fintype.sum_prod_type, Fintype.prod_sum, sum_mul_sum]
      apply sum_congr rfl
      intro f _
      apply sum_congr rfl
      intro j _
      rw [prod_mul_distrib]
      exact mul_mul_mul_comm _ _ _ _
    rw [eq,Matrix.one_apply]
    by_cases pass : ∀ i, dot (a x i) (b y i) = 0
    · simp [pass, fits _ _ pass]
    · push_neg at pass
      obtain ⟨i,hi⟩ := pass
      have ne : x ≠ y := by rintro rfl; exact hi (diag x i)
      have zero : 1 + dot (a x i) (b y i) = 0 := by
        generalize dot (a x i) (b y i) = z at hi ⊢
        revert hi
        revert z
        decide
      rw [prod_eq_zero (mem_univ i) zero,zero_mul,if_neg ne]
  have bd := (Matrix.rank_mul_le_left L R).trans L.rank_le_card_width
  rw [eye,Matrix.rank_one] at bd
  simpa [I,Fintype.card_fun] using bd

#print axioms filterRank

end Dense
