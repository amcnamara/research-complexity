import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod
import Mathlib.Algebra.Field.Basic

/-! The multiplicity and endpoint argument for (9). Only the target
path sums occur in this statement. No real graph coefficients are reduced. -/

namespace BankWalk

noncomputable section

variable {P F I J K : Type*} [Field F] [Fintype I] [Fintype K]

def output (U : P → I → K → F) (V : P → K → J → F) (p : P) (i : I) (j : J) : F :=
  ∑ k, U p i k * V p k j

/-- Take a left inverse for the independent differences of a walk.
It recovers each right word from the rows of the walk sum. -/
lemma recover (U : P → I → K → F) (V : P → K → J → F)
    (W : P → K → I → F)
    [DecidableEq K]
    (left : ∀ p k l, ∑ i, W p k i * U p i l = if l = k then 1 else 0)
    (p : P) (k : K) (j : J) :
    ∑ i, W p k i * output U V p i j = V p k j := by
  simp only [output, Finset.mul_sum]
  rw [Finset.sum_comm]
  simp only [← mul_assoc, ← Finset.sum_mul, left]
  simp

/-- A deterministic representative for every attained fiber. -/
def rep {E : Type*} [Nonempty P] (f : P → E) (e : E) : P := by
  classical
  exact if h : ∃ p, f p = e then Classical.choose h else Classical.arbitrary P

lemma same {E : Type*} [Nonempty P] (f : P → E) (p : P) : f (rep f (f p)) = f p := by
  classical
  have h : ∃ q, f q = f p := ⟨p, rfl⟩
  rw [rep, dif_pos h]
  exact Classical.choose_spec h

/-- K indexes the steps, E endpoints and H a spanning list of reduced
cycle sums. P contains walks with fixed start. The two independence
hypotheses are written as a left inverse and uniqueness of coefficients.
The walk is specified by its increments and the right vertices. -/
theorem count {E H : Type*} [Nonempty P] [Fintype P] [Fintype E] [Fintype H]
    [Fintype F] [DecidableEq K]
    (U : P → I → K → F) (V : P → K → J → F) (W : P → K → I → F)
    (left : ∀ p k l, ∑ i, W p k i * U p i l = if l = k then 1 else 0)
    (right : ∀ p (a b : K → F), (∀ j, ∑ k, a k * V p k j = ∑ k, b k * V p k j) → a = b)
    (walk : ∀ p q, U p = U q → V p = V q → p = q)
    (dest : P → E) (cycles : H → I → J → F)
    (closes : ∀ p q, dest p = dest q → ∃ z : H → F, ∀ i j,
      output U V p i j - output U V q i j = ∑ h, z h * cycles h i j) :
    Fintype.card P ≤ Fintype.card E * Fintype.card F ^ Fintype.card H *
      Fintype.card F ^ (Fintype.card K * Fintype.card K) := by
  classical
  let T := output U V
  choose z hz using fun p => closes p (rep dest (dest p)) (same dest p).symm
  let coeff : P → K → K → F := fun p k l => ∑ i, W p k i * U (rep T (T p)) i l
  have expand (p : P) (k : K) (j : J) :
      ∑ l, coeff p k l * V (rep T (T p)) l j = V p k j := by
    simp only [coeff, Finset.sum_mul, mul_assoc]
    rw [Finset.sum_comm]
    simp only [← Finset.mul_sum]
    change ∑ i, W p k i * T (rep T (T p)) i j = _
    rw [same T p]
    exact recover U V W left p k j
  let enc : P → (E × (H → F)) × (K → K → F) := fun p => ((dest p, z p), coeff p)
  have faithful : Function.Injective enc := by
    intro p q h
    obtain ⟨hpair, hw⟩ := Prod.mk.inj h
    obtain ⟨hd, hz'⟩ := Prod.mk.inj hpair
    have ht : T p = T q := by
      funext i j
      have h₁ := hz p i j
      rw [hd, hz'] at h₁
      exact sub_left_inj.mp (h₁.trans (hz q i j).symm)
    have hv : V p = V q := by
      funext k j
      rw [← expand p k j, ← expand q k j, ht, hw]
    apply walk p q _ hv
    funext i
    apply right q
    intro j
    have he := congrFun (congrFun ht i) j
    simp only [T, output] at he
    rw [hv] at he
    exact he
  simpa only [Fintype.card_prod, Fintype.card_fun, ← pow_mul] using
    Fintype.card_le_of_injective enc faithful

#print axioms recover
#print axioms count

end
end BankWalk
