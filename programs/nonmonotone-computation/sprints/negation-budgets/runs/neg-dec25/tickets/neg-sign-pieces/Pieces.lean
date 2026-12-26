import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

/- Proof exchange on disjoint switches. Each row of each mask records
   which word supplies a whole local state, or an already fixed state. -/
namespace Pieces
open Finset

abbrev Word (k : ℕ) := Fin k → Bool
abbrev Mask (k : ℕ) := Finset (Fin k)

variable {k : ℕ}

/-- In active mode A supplies a and B supplies l. In idle mode A supplies u
and B supplies v. The forbidden pairs are a with v and u with l. -/
def bad (a b : Bool) : Prop :=
  (a = true ∧ b = false) ∨ (a = false ∧ b = true)

/-- If tests cannot be refreshed, c is the state justifying absence
of a AND v, and d is the state justifying absence of u AND l. -/
def stale (a b c d : Bool) : Prop :=
  (c = true ∧ b = false) ∨ (c = false ∧ a = true) ∨
  (d = true ∧ a = false) ∨ (d = false ∧ b = true)

theorem literal (a b c d : Bool) :
    ¬ stale a b c d ↔ a = b ∧ a = c ∧ a = d := by
  cases a <;> cases b <;> cases c <;> cases d <;> simp [stale]

def split (U V : Mask k) := (U \ V) ∪ (V \ U)

def paste (U : Mask k) (X Y : Word k) : Word k :=
  fun i => if i ∈ U then X i else Y i

theorem fresh (U V : Mask k) (X Y : Word k) :
    (∀ i, ¬ bad (paste U X Y i) (paste V X Y i)) ↔
    ∀ i ∈ split U V, X i = Y i := by
  apply forall_congr'
  intro i
  by_cases hu : i ∈ U <;> by_cases hv : i ∈ V <;>
    cases hx : X i <;> cases hy : Y i <;> simp [bad, paste, split, hu, hv, hx, hy]

theorem split_card (U V : Mask k) :
    (split U V).card + 2 * (U ∩ V).card = U.card + V.card := by
  have disj : Disjoint (U \ V) (V \ U) := by
    exact disjoint_left.mpr fun _ h g => (mem_sdiff.mp h).2 (mem_sdiff.mp g).1
  rw [split, card_union_of_disjoint disj]
  have h := card_sdiff_add_card_inter U V
  have g := card_sdiff_add_card_inter V U
  rw [inter_comm V U] at g
  omega

/-- A union in a left comb is a prefix and isolated extra leaves. In
the other comb it is a suffix and isolated extra leaves. If there is
no nonsingleton piece, use the small-set alternative in budget. -/
theorem reverse_comb (U V P Q : Mask k) {b r : ℕ}
    (size : 2 ≤ b) (lo : b ≤ U.card + V.card) (hi : U.card + V.card + b ≤ 2*k)
    (pre : ∀ i ∈ P, ∀ j, j ≤ i → j ∈ P)
    (suf : ∀ i ∈ Q, ∀ j, i ≤ j → j ∈ Q)
    (left : P ⊆ U) (right : Q ⊆ V)
    (budget : U.card + V.card ≤ r ∨ (U \ P).card + (V \ Q).card + 1 ≤ r) :
    b ≤ (split U V).card + 2*(r-1) := by
  have h := split_card U V
  rcases budget with small | extra
  · omega
  by_cases overlap : ∃ i, i ∈ P ∧ i ∈ Q
  · obtain ⟨i, hp, hq⟩ := overlap
    have all : U ∪ V = univ := by
      apply eq_univ_of_forall
      intro j
      rcases le_total j i with hj | hj
      · exact mem_union_left _ (left (pre i hp j hj))
      · exact mem_union_right _ (right (suf i hq j hj))
    have count := card_union_add_card_inter U V
    rw [all, card_univ, Fintype.card_fin] at count
    omega
  · have sub : U ∩ V ⊆ (U \ P) ∪ (V \ Q) := by
      intro i hi
      obtain ⟨hu,hv⟩ := mem_inter.mp hi
      by_cases hp : i ∈ P
      · exact mem_union_right _ (mem_sdiff.mpr ⟨hv, fun hq => overlap ⟨i,hp,hq⟩⟩)
      · exact mem_union_left _ (mem_sdiff.mpr ⟨hu,hp⟩)
    have c := (card_le_card sub).trans (card_union_le _ _)
    omega

/-- A class sharing a cut is injected into assignments off the split set. -/
theorem one_class (U V : Mask k) (F : Finset (Word k))
    (ok : ∀ X ∈ F, ∀ Y ∈ F, ∀ i, ¬ bad (paste U X Y i) (paste V X Y i)) :
    F.card * 2^(split U V).card ≤ 2^k := by
  let rest := univ \ split U V
  let f : ↥F → (↥rest → Bool) := fun x i => x.val i.val
  have inj : Function.Injective f := by
    intro x y eq
    apply Subtype.ext
    funext i
    by_cases hi : i ∈ split U V
    · exact (fresh U V x.val y.val).mp (ok _ x.property _ y.property) i hi
    · exact congrFun eq ⟨i,mem_sdiff.mpr ⟨mem_univ _,hi⟩⟩
  have count := Fintype.card_le_of_injective f inj
  rw [Fintype.card_coe, Fintype.card_fun, Fintype.card_bool, Fintype.card_coe] at count
  have dim : rest.card + (split U V).card = k := by
    simpa using card_sdiff_add_card_eq_card (subset_univ (split U V))
  apply (Nat.mul_le_mul_right (2^(split U V).card) count).trans
  rw [← pow_add, dim]

/-- The class assignment, and both masks indexed by classes, are arbitrary.
The conclusion counts the whole cube, without paying for the number of
different masks separately. -/
theorem adaptive {ι : Type} [Fintype ι] (record : Word k → ι)
    (U V : ι → Mask k) (d : ℕ)
    (large : ∀ c, d ≤ (split (U c) (V c)).card)
    (ok : ∀ c X Y, record X = c → record Y = c → ∀ i,
      ¬ bad (paste (U c) X Y i) (paste (V c) X Y i)) :
    2^d ≤ Fintype.card ι := by
  classical
  let F (c : ι) := univ.filter fun x => record x = c
  have count (c : ι) : (F c).card * 2^d ≤ 2^k := by
    apply le_trans (Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide : 0 < 2) (large c)))
    apply one_class
    intro x hx y hy
    exact ok c x y (mem_filter.mp hx).2 (mem_filter.mp hy).2
  have total : (∑ c, (F c).card) = 2^k := by
    simpa [F, Word, Fintype.card_fun] using sum_card_fiberwise_eq_card_filter univ univ record
  have h := sum_le_sum (s := univ) (fun c _ => count c)
  rw [← sum_mul, total, sum_const, card_univ, Nat.nsmul_eq_mul, Nat.mul_comm (2^k)] at h
  exact Nat.le_of_mul_le_mul_right h (by exact Nat.pow_pos (by decide))

#print axioms literal
#print axioms fresh
#print axioms reverse_comb
#print axioms one_class
#print axioms adaptive
end Pieces
