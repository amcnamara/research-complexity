import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators

/- E indexes only the moving positions after setting every other bit
   to the background. owner assigns one direction to each moving bit.
   A directed cycle gives a balanced direction at every incident vertex. -/
namespace IsolationSwitch

abbrev K := ZMod 2
variable {E I V J : Type}

def move (owner : E → I) (x : E → Bool) (z : I → Bool) (e : E) : Bool :=
  xor (x e) (z (owner e))

def num (b : Bool) : ℤ := if b then 1 else 0

theorem faithful (owner : E → I) (onto : Function.Surjective owner)
    (x : E → Bool) (z : I → Bool) :
    move owner x z = x ↔ z = fun _ => false := by
  constructor
  · intro h
    funext i
    obtain ⟨e,rfl⟩ := onto i
    have he := congrFun h e
    simp only [move] at he
    cases v : z (owner e) <;> cases b : x e <;> simp_all
  · rintro rfl
    funext e
    simp [move]

variable [Fintype I] [DecidableEq I]

def counts (part : V → Finset E) (x : E → Bool) (v : V) : ℤ :=
  ∑ e ∈ part v, num (x e)

theorem sameCounts (part : V → Finset E) (owner : E → I) (x : E → Bool)
    (balance : ∀ v i, (∑ e ∈ part v, if owner e = i then 1 - 2 * num (x e) else 0) = 0)
    (z : I → Bool) : counts part (move owner x z) = counts part x := by
  funext v
  have each (e : E) :
      num (move owner x z e) =
      num (x e) + ∑ i, (if owner e = i then 1 - 2 * num (x e) else 0) * num (z i) := by
    simp only [ite_mul, zero_mul, Finset.sum_ite_eq, Finset.mem_univ, ↓reduceIte]
    cases h : x e <;> cases b : z (owner e) <;> simp [move, num, b, h]
  unfold counts
  simp_rw [each]
  rw [Finset.sum_add_distrib, Finset.sum_comm (s := part v)]
  simp_rw [← Finset.sum_mul, balance, zero_mul]
  simp

def mon (S : Finset E) (x : E → Bool) : K :=
  ∏ e ∈ S, if x e then 1 else 0

theorem cancel (owner : E → I) (x : E → Bool)
    (S : Finset E) (small : S.card < Fintype.card I) :
    ∑ z : I → Bool, mon S (move owner x z) = 0 := by
  have miss : ¬ (Finset.univ : Finset I) ⊆ S.image owner := by
    intro h
    have k := (Finset.card_le_card h).trans Finset.card_image_le
    rw [Finset.card_univ] at k
    exact Nat.not_le_of_lt small k
  obtain ⟨i,_,hi⟩ := Finset.not_subset.mp miss
  let flip (z : I → Bool) := fun j => if j = i then !(z j) else z j
  apply Finset.sum_involution (fun z _ => flip z)
  · intro z _
    have h : mon S (move owner x (flip z)) = mon S (move owner x z) := by
      apply Finset.prod_congr rfl
      intro e he
      have ne : owner e ≠ i := fun g => hi (Finset.mem_image.mpr ⟨e, he, g⟩)
      simp [move, flip, ne]
    rw [h, ← two_mul]
    have h2 : (2 : K) = 0 := by decide
    rw [h2, zero_mul]
  · intro z _ _ h
    have eq := congrFun h i
    cases b : z i <;> simp [flip, b] at eq
  · intro _ _
    exact Finset.mem_univ _
  · intro z _
    funext j
    by_cases h : j = i <;> simp [flip, h]

/-- The input monomial expansion only needs to isolate on the count fiber.
    No exact specification away from it is used. -/
theorem countedDegree [Fintype E] [DecidableEq E] [Fintype J] (part : V → Finset E)
    (owner : E → I) (onto : Function.Surjective owner) (x : E → Bool)
    (balance : ∀ v i, (∑ e ∈ part v, if owner e = i then 1 - 2 * num (x e) else 0) = 0)
    (s : J → Finset E) (c : J → K)
    (iso : ∀ y, counts part y = counts part x →
      (∑ j, c j * mon (s j) y) = if y = x then 1 else 0) :
    ∃ j, Fintype.card I ≤ (s j).card := by
  classical
  by_contra h
  have small (j : J) : (s j).card < Fintype.card I :=
    Nat.lt_of_not_ge fun e => h ⟨j,e⟩
  have e : (1 : K) = 0 := by
    calc
      _ = ∑ z : I → Bool, ∑ j, c j * mon (s j) (move owner x z) := by
        simp_rw [fun z => iso _ (sameCounts part owner x balance z), faithful owner onto x]
        simp
      _ = 0 := by
        rw [Finset.sum_comm]
        simp_rw [← Finset.mul_sum, fun j => cancel owner x (s j) (small j)]
        simp
  exact one_ne_zero e

#print axioms faithful
#print axioms sameCounts
#print axioms cancel
#print axioms countedDegree
end IsolationSwitch
