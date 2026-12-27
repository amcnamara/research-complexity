import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.BigOperators

/- A physical block has an odd number of positions. Bob can predict the only
possible common decoded value given its address parity. A wrong prediction
leads to a constant witness or a parity disagreement on bijective tables. -/
namespace ProjectionGap.Block
noncomputable section
open scoped Classical
abbrev Bit := ZMod 2
abbrev Table := Bit → Bool

def key (b : Table) (z : Bool) : Bit := if b 0 = z then 0 else 1

lemma two (x : Bit) : x = 0 ∨ x = 1 :=
  (by decide : ∀ a : Bit, a = 0 ∨ a = 1) x

lemma at_key {b : Table} (hb : b 0 ≠ b 1) (z : Bool) (a : Bit) :
    b a = z ↔ a = key b z := by
  have cases : ∀ p q r : Bool, p ≠ q → (q = r ↔ p ≠ r) := by decide
  rcases two a with rfl|rfl
  · by_cases h : b 0 = z <;> simp [key,h]
  · rw [cases _ _ z hb]
    by_cases h : b 0 = z <;> simp [key,h]

variable {J : Type} [Fintype J]

def parity (x : J → Bit) : Bit := ∑ i, x i

def proposal (b : J → Table) (z : Bool) : Bit := parity fun i => key (b i) z

def predict (b : J → Table) (p : Bit) : Bool :=
  if h : ∃ i, b i 0 = b i 1 then b h.choose 0
  else if proposal b false = p then false else true

theorem opposite (odd : ∃ k : ℕ, Fintype.card J = 2*k+1) (b : J → Table) :
    proposal b false ≠ proposal b true := by
  have unit (i : J) : key (b i) false + key (b i) true = 1 := by
    cases h : b i 0 <;> simp [key,h]
  have total : proposal b false + proposal b true = 1 := by
    unfold proposal parity
    rw [← Finset.sum_add_distrib]
    obtain ⟨k,hk⟩ := odd
    have twoZero : (2 : Bit) = 0 := by decide
    simp [unit, hk, twoZero]
  intro eq
  rw [eq] at total
  exact (by decide : ∀ a : Bit, a + a ≠ 1) _ total

/-- This is the entire enlarged state for a mismatching center. -/
theorem route (odd : ∃ k : ℕ, Fintype.card J = 2*k+1) (b : J → Table)
    (p : Bit) (z : Bool) (hz : predict b p ≠ z) :
    (∃ i, ∀ a, b i a ≠ z) ∨
    ((∀ i, b i 0 ≠ b i 1) ∧ proposal b z ≠ p) := by
  unfold predict at hz
  split at hz
  next h =>
    left
    refine ⟨h.choose, ?_⟩
    intro a
    rcases two a with rfl|rfl
    · exact hz
    · rw [← h.choose_spec]
      exact hz
  next h =>
    right
    refine ⟨not_exists.mp h, ?_⟩
    intro eq
    apply hz
    cases z
    · simp [eq]
    · rw [← eq, if_neg (opposite odd b)]

theorem correct (odd : ∃ k : ℕ, Fintype.card J = 2*k+1) (b : J → Table)
    (x : J → Bit) (z : Bool) (agree : ∀ i, b i (x i) = z) :
    predict b (parity x) = z := by
  by_contra contra
  rcases route odd b _ _ contra with ⟨i,hi⟩ | ⟨bij,wrong⟩
  · exact hi (x i) (agree i)
  · apply wrong
    unfold proposal
    exact congrArg parity (funext fun i => ((at_key (bij i) z (x i)).mp (agree i)).symm)

theorem conflict (odd : ∃ k : ℕ, Fintype.card J = 2*k+1) (b : J → Table)
    (x : J → Bit) (center : J)
    (h : predict b (parity x) ≠ b center (x center)) :
    ∃ i, i ≠ center ∧ b i (x i) ≠ b center (x center) := by
  by_contra no
  apply h
  apply correct odd
  intro i
  by_cases eq : i = center
  · rw [eq]
  · by_contra bad
    exact no ⟨i,eq,bad⟩

omit [Fintype J] in
/-- At a binary interval split the two parities suffice to choose a child.
The argument applies anew at every shared state. -/
theorem splitParity (x y : J → Bit) (L R : Finset J) (dis : Disjoint L R)
    (ne : (∑ i ∈ L ∪ R, x i) ≠ ∑ i ∈ L ∪ R, y i)
    (left : (∑ i ∈ L, x i) = ∑ i ∈ L, y i) :
    (∑ i ∈ R, x i) ≠ ∑ i ∈ R, y i := by
  intro right
  rw [Finset.sum_union dis, Finset.sum_union dis, left, right] at ne
  exact ne rfl

#print axioms route
#print axioms correct
#print axioms conflict
#print axioms splitParity
end
end ProjectionGap.Block
