import Mathlib.Algebra.Field.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Finset.Union
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Shield
open Finset

-- Two full slope blocks with few permanent representatives.
theorem thin (rows : Finset ℕ) (w : ℕ → ℕ) (d : ℕ)
    (many : 4 ≤ rows.card) (slack : 2*(∑ r ∈ rows, w r) < rows.card*d) :
    ∃ i ∈ rows, ∃ j ∈ rows, i ≠ j ∧ w i ≤ d ∧ w j ≤ d := by
  let L := rows.filter fun i => w i ≤ d
  have heavy : (rows \ L).card*d ≤ ∑ r ∈ rows, w r := by
    calc
      _ = ∑ _r ∈ rows \ L, d := by simp
      _ ≤ ∑ r ∈ rows \ L, w r := by
        apply sum_le_sum
        intro r hr
        obtain ⟨h,n⟩ := mem_sdiff.mp hr
        exact le_of_not_ge (fun z => n (mem_filter.mpr ⟨h,z⟩))
      _ ≤ _ := sum_le_sum_of_subset sdiff_subset
  have big : 1 < L.card := by
    by_contra! few
    have := card_sdiff_add_card_eq_card (show L ⊆ rows from filter_subset _ _)
    have a : rows.card ≤ 2*(rows \ L).card := by omega
    have b := Nat.mul_le_mul_right d a
    rw [Nat.mul_assoc] at b
    omega
  obtain ⟨i,hi,j,hj,h⟩ := one_lt_card.mp big
  exact ⟨i,(mem_filter.mp hi).1,j,(mem_filter.mp hj).1,h,
    (mem_filter.mp hi).2,(mem_filter.mp hj).2⟩

section Field
variable {K : Type*} [Field K] [DecidableEq K]

-- A pool (x,y) contains intercept y-d*x on slope d.
def cross (d e : K) (ab : K × K) : K × K :=
  let x := (ab.2-ab.1)/(d-e)
  (x,ab.1+d*x)

def excluded (d e : K) (A B : Finset K) :=
  (A ×ˢ B).image (cross d e)

theorem count (d e : K) (A B : Finset K) :
    (excluded d e A B).card ≤ A.card * B.card := by
  unfold excluded
  exact card_image_le.trans (card_product _ _).le

theorem avoid (d e x y : K) (A B : Finset K) (diff : d ≠ e)
    (keep : (x,y) ∉ excluded d e A B) : y-d*x ∉ A ∨ y-e*x ∉ B := by
  by_contra! bad
  have eq : ((y-e*x)-(y-d*x))/(d-e) = x := by
    apply (div_eq_iff (sub_ne_zero.mpr diff)).mpr
    ring
  apply keep
  refine mem_image.mpr ⟨(y-d*x,y-e*x), mem_product.mpr bad, ?_⟩
  simp only [cross, eq, sub_add_cancel]

theorem perSlope (d e r : K) (A B : Finset K) :
    ((excluded d e A B).image fun p => p.2-r*p.1).card ≤ A.card*B.card :=
  card_image_le.trans (count _ _ _ _)

end Field

-- The second member of a residual pair may lie outside the pool.
def hit (f : ℕ → ℕ) (P U : Finset ℕ) :=
  ∃ i ∈ P, i ∈ U ∧ ∃ j ∈ U, j ≠ i ∧ f j = f i

def two (f : ℕ → ℕ) (U : Finset ℕ) (v : ℕ) :=
  ∃ a ∈ U, ∃ b ∈ U, a ≠ b ∧ f a = v ∧ f b = v

theorem another (f : ℕ → ℕ) (R : Finset ℕ) (i : ℕ) (h : two f R (f i)) :
    ∃ j ∈ R, j ≠ i ∧ f j = f i := by
  obtain ⟨a,ha,b,hb,ne,ea,eb⟩ := h
  by_cases k : a = i
  · exact ⟨b,hb,by omega,eb⟩
  · exact ⟨a,ha,k,ea⟩

-- R stays present. U may additionally contain arbitrary hidden labels.
theorem preserve (f : ℕ → ℕ) (P X R U : Finset ℕ)
    (fixed : R ⊆ U) (within : U ⊆ X)
    (reps : ∀ v, two f X v → two f R v)
    (reserve : ∀ i ∈ P, i ∈ X → i ∉ R → ∃ a ∈ P, a ∈ R ∧ two f X (f a)) :
    hit f P U ↔ hit f P X := by
  constructor
  · rintro ⟨i,p,h,j,k,r⟩
    exact ⟨i,p,within h,j,within k,r⟩
  · rintro ⟨i,p,h,j,k,ne,eq⟩
    have keep (a : ℕ) (ha : a ∈ P) (b : a ∈ R) (twoX : two f X (f a)) :
        hit f P U := by
      obtain ⟨l,hl,good⟩ := another f R a (reps _ twoX)
      exact ⟨a,ha,fixed b,l,fixed hl,good⟩
    by_cases r : i ∈ R
    · exact keep i p r ⟨j,k,i,h,ne,eq,rfl⟩
    · obtain ⟨a,ha,b,t⟩ := reserve i p h r
      exact keep a ha b t

#print axioms thin
#print axioms count
#print axioms avoid
#print axioms perSlope
#print axioms another
#print axioms preserve
end Shield
