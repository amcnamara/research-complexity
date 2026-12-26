import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith

/-! Size and placement interfaces for the two layer-count bounds.
No circuit lower bound is formalized here. -/
namespace LayerCaps

/-- The variable graph occupies S. It is joined to a complete set T.
Each remaining vertex sees only vertices in T. Thus a large clique
contains the required number of distinct vertices from S. -/
theorem coreSize {V : Type*} [DecidableEq V] (S T C : Finset V)
    (E : V → V → Prop) (hC : ∀ x ∈ C, ∀ y ∈ C, x ≠ y → E x y)
    (extra : ∀ x ∉ S ∪ T, ∀ y, E x y → y ∈ T)
    (l : ℕ) (hl : 2 ≤ l) (large : l + T.card ≤ C.card) :
    l ≤ (C ∩ S).card := by
  have sub : C ⊆ S ∪ T := by
    intro x hx
    by_contra h
    have erase : C.erase x ⊆ T := by
      intro y hy
      obtain ⟨yne, yc⟩ := Finset.mem_erase.mp hy
      exact extra x h y (hC x hx y yc yne.symm)
    have bound := Finset.card_le_card erase
    rw [Finset.card_erase_of_mem hx] at bound
    omega
  have sub' : C ⊆ (C ∩ S) ∪ T := by
    intro x hx
    rcases Finset.mem_union.mp (sub hx) with hs | ht
    · exact Finset.mem_union_left _ (Finset.mem_inter.mpr ⟨hx, hs⟩)
    · exact Finset.mem_union_right _ ht
  have bound := le_trans (Finset.card_le_card sub') (Finset.card_union_le _ _)
  omega

/-- Bounds for the constant-one edge count B, with all r variable edges
inside the small graph. Here z and l are its vertex and clique counts. -/
theorem available (v k N z l r B F : ℕ)
    (hv : 256 ≤ v) (hk : v ≤ 2*k) (hk' : 2*k ≤ v+1)
    (hN : 2*N+v = v*v) (hz : 64*z ≤ v) (hl : l ≤ z)
    (low : (k-l)*(k-l-1) ≤ 2*B) (high : 2*(B+r) ≤ (k+z)*(k+z))
    (free : (v-k-z)*(k-l) ≤ F) :
    3*(B+r) ≤ N ∧ 2*N ≤ 3*(B+F) := by
  have h₁ := Nat.mul_le_mul (show 25*(k+z) ≤ 13*v by omega)
    (show 25*(k+z) ≤ 13*v by omega)
  have h₂ := Nat.mul_le_mul (show 12*v ≤ 25*(k-l) by omega)
    (show 12*v ≤ 25*(k-l-1) by omega)
  have h₃ := Nat.mul_le_mul (show 12*v ≤ 25*(v-k-z) by omega)
    (show 12*v ≤ 25*(k-l) by omega)
  have h₄ := Nat.mul_le_mul_right v hv
  constructor
  · nlinarith only [hN, high, h₁, h₄]
  · nlinarith only [hN, low, free, h₂, h₃]

/-- With m actual edges per block the last partial block costs at most
m layers, including the weight zero used for the first block. -/
theorem narrow (d m r q : ℕ) (pos : 0 < m) (upper : m ≤ 3*r)
    (pack : (d-1)/m ≤ 6 * (2^q-1)) : d ≤ 18 * 2^q * r := by
  have h := (Nat.div_lt_iff_lt_mul pos).mp (Nat.lt_succ_of_le pack)
  change d - 1 < (6 * (2^q-1) + 1) * m at h
  have pow : 1 ≤ 2^q := Nat.one_le_two_pow
  have prod := Nat.mul_le_mul (show 6 * (2^q-1) + 1 ≤ 6 * 2^q by omega) upper
  have h' : d ≤ 6 * 2^q * (3*r) := le_trans (by omega : d ≤ (6 * (2^q-1)+1)*m) prod
  nlinarith only [h']

#print axioms coreSize
#print axioms available
#print axioms narrow

end LayerCaps
