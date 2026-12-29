import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Card

namespace RecodedRim

def table : Array (List Nat) := #[
  [6, 9],
  [12, 15],
  [33, 34],
  [37, 38],
  [39, 40],
  [42, 45],
  [63, 64],
  [69, 70],
  [74, 77],
  [80, 83],
  [101, 102],
  [104, 107],
  [106, 109],
  [110, 113],
  [131, 132],
  [137, 138],
  [5, 7, 9],
  [137, 139, 141],
  [69, 71, 73, 74],
  [70, 73, 75, 77],
  [38, 39, 41, 43, 45],
  [101, 103, 105, 106, 107],
  [20, 23, 25, 27, 29, 31, 33, 35],
  [111, 113, 115, 117, 119, 121, 123, 124],
  [22, 25, 27, 29, 31, 33, 35, 37, 39, 41, 43, 45],
  [101, 103, 105, 107, 109, 111, 113, 115, 117, 119, 121, 122]]

def row (i : Fin 26) : List Nat := table[i.val]'(show i.val < 26 from i.isLt)
def first (i : Fin 16) : Fin 26 := ⟨i.val, by omega⟩

abbrev Meets (s : Finset Nat) := ∀ i : Fin 26, ∃ j ∈ row i, j ∈ s

set_option maxRecDepth 6000
set_option maxHeartbeats 3000000

theorem separate : ∀ i k : Fin 16, ∀ j ∈ row (first i),
    j ∈ row (first k) → i = k := by decide +kernel

theorem lower {s : Finset Nat} (h : Meets s) : 16 ≤ s.card := by
  choose pos hpos hin using h
  let pick : Fin 16 → ↥s := fun i => ⟨pos (first i), hin (first i)⟩
  have inj : Function.Injective pick := by
    intro i k e
    have he : pos (first i) = pos (first k) := congrArg Subtype.val e
    exact separate i k _ (hpos _) (he.symm ▸ hpos (first k))
  simpa only [Fintype.card_fin, Fintype.card_coe] using Fintype.card_le_of_injective pick inj

def chosen : Finset Nat := [9,12,33,37,39,42,63,69,77,80,101,104,106,113,131,137].toFinset

theorem upper : Meets chosen ∧ chosen.card = 16 := by decide +kernel

theorem distinguish {s : Finset Nat} (h : Meets s) (x y : Nat → Bool)
    (diff : ∃ i, ∀ j ∈ row i, x j ≠ y j) :
    ∃ j ∈ s, x j ≠ y j := by
  obtain ⟨i, hi⟩ := diff
  obtain ⟨j, hj, inS⟩ := h i
  exact ⟨j, inS, hi j hj⟩

/-- Read one union of inverse row supports, with no forward use limit.
    The local test only needs to be correct on the legal inputs. -/
theorem inverse {I J : Type} [DecidableEq J] (s : Finset I) (support : I → Finset J)
    (decode : (J → Bool) → I → Bool) (legal : (J → Bool) → Prop)
    (answer : (J → Bool) → Bool) (cap : Nat)
    (bound : ∀ i ∈ s, (support i).card ≤ cap)
    (localRow : ∀ i ∈ s, ∀ x y, (∀ j ∈ support i, x j = y j) → decode x i = decode y i)
    (test : ∀ x y, legal x → legal y → (∀ i ∈ s, decode x i = decode y i) →
      answer x = answer y) :
    ∃ u : Finset J, u.card ≤ s.card * cap ∧
      ∀ x y, legal x → legal y → (∀ j ∈ u, x j = y j) → answer x = answer y := by
  refine ⟨s.biUnion support, Finset.card_biUnion_le_card_mul s support cap bound, ?_⟩
  intro x y hx hy agree
  refine test x y hx hy ?_
  intro i hi
  exact localRow i hi x y (fun j hj => agree j (Finset.mem_biUnion.mpr ⟨i, hi, hj⟩))

#print axioms separate
#print axioms lower
#print axioms upper
#print axioms distinguish
#print axioms inverse
end RecodedRim
