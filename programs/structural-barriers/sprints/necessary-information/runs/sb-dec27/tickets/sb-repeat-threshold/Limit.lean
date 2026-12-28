import Translate

/-! The threshold with no asymptotic conventions hidden in constants.
At stage i a factor m requires a graph of size at most n(i)·2^n(i)/m.
All quantifiers in both directions refer to the same graph model. -/
namespace Threshold

def Saves (n k m : ℕ) : Prop :=
  ∃ (G : Type) (_inst : Fintype G) (P : Graph G),
    Admissible n k P ∧ m * Fintype.card G ≤ n*2^n

theorem exists_graph (n b k : ℕ) (hb : 0 < b) (le : 2*b ≤ k) :
    ∃ (G : Type) (_inst : Fintype G) (P : Graph G),
      Admissible n k P ∧ Fintype.card G + 4 ≤ (2*((n+b-1)/b)+11)*2^n := by
  obtain ⟨G,g,P,legal,cost,ok⟩ := upper n b hb
  exact ⟨G,g,P,⟨legal,fun y => (ok y).1.trans (Nat.add_le_add_left le _),
    fun y => (ok y).2.1,fun y => (ok y).2.2.1,fun y => (ok y).2.2.2⟩,cost⟩

theorem sufficient {n k m : ℕ} (hm : 0 < m) (hn : 32*m ≤ n) (hk : 16*m ≤ k) :
    Saves n k m := by
  have pos : 0 < 8*m := by omega
  obtain ⟨G,g,P,ok,cost⟩ := exists_graph n (8*m) k pos (by omega)
  refine ⟨G,g,P,ok,?_⟩
  let q := (n+8*m-1)/(8*m)
  have qbound : q*(8*m) ≤ n+8*m-1 := Nat.div_mul_le_self _ _
  have main : m * (2*q+11) ≤ n := by
    linarith only [hn,qbound.trans (Nat.sub_le _ _)]
  exact (Nat.mul_le_mul_left m ((Nat.le_add_right _ _).trans cost)).trans
    (by rw [← Nat.mul_assoc]; exact Nat.mul_le_mul_right (2^n) main)

theorem necessary {n k m : ℕ} (hn : 0 < n) (h : Saves n k m) :
    m ≤ 1014 * 2^k := by
  obtain ⟨G,g,P,ok,price⟩ := h
  have nz : 0 < Fintype.card G := Fintype.card_pos_iff.mpr ⟨P.root⟩
  have le := price.trans (lower hn P ok)
  rw [← Nat.mul_assoc] at le
  exact Nat.le_of_mul_le_mul_right le nz

def Grows (f : ℕ → ℕ) := ∀ m, ∃ i, ∀ j ≥ i, m ≤ f j

/-- Divergence of the allowed extra queries is necessary and sufficient
for the optimal ratio to go to zero along the given sequence. -/
theorem threshold {n k : ℕ → ℕ} (hn : Grows n) :
    (∀ m, 0 < m → ∃ i, ∀ j ≥ i, Saves (n j) (k j) m) ↔ Grows k := by
  constructor
  · intro savings b
    obtain ⟨i,hi⟩ := hn 1
    obtain ⟨a,ha⟩ := savings (1014*2^b+1) (by omega)
    refine ⟨max i a,fun j hj => ?_⟩
    have le := necessary (hi j (by omega)) (ha j (by omega))
    by_contra! bad
    have := Nat.pow_le_pow_right (show 0 < 2 by decide) bad.le
    omega
  intro grow m hm
  obtain ⟨i,hi⟩ := hn (32*m)
  obtain ⟨a,ha⟩ := grow (16*m)
  exact ⟨max i a,fun j hj => sufficient hm (hi j (by omega)) (ha j (by omega))⟩

#print axioms sufficient
#print axioms necessary
#print axioms threshold
end Threshold
