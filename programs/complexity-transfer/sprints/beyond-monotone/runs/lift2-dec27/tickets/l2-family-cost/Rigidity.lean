import Mathlib.Combinatorics.Hall.Finite
import Mathlib.Data.Fintype.Prod
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- The combinatorial steps after restricting to unspoiled target rows.
   Uniform assignment counts enter the first two statements as hypotheses. -/
namespace FamilyCost
open Finset

/-- If compatible pairs exhaust all samples, every one attains the cap. -/
theorem saturation {α : Type*} (s : Finset α) (f : α → ℕ) (m : ℕ)
    (card : s.card = 128) (cap : ∀ i ∈ s, f i ≤ m)
    (total : ∑ i ∈ s, f i = 128*m) : ∀ i ∈ s, f i = m := by
  intro i hi
  by_contra h
  have lt := Finset.sum_lt_sum cap ⟨i, hi, lt_of_le_of_ne (cap i hi) h⟩
  rw [total, Finset.sum_const, card, Nat.nsmul_eq_mul] at lt
  exact (lt_irrefl _ lt)

/-- Every sample has at least one enabled tuple. Equal total implies uniqueness. -/
theorem oneEach {α : Type*} (s : Finset α) (f : α → ℕ)
    (cover : ∀ i ∈ s, 1 ≤ f i)
    (total : ∑ i ∈ s, f i = s.card) : ∀ i ∈ s, f i = 1 := by
  intro i hi
  by_contra h
  have lt := Finset.sum_lt_sum cover ⟨i, hi, lt_of_le_of_ne (cover i hi) (Ne.symm h)⟩
  rw [total, Finset.sum_const, Nat.nsmul_eq_mul, mul_one] at lt
  exact (lt_irrefl _ lt)

/-- Injective use of 16 ports per row and pairwise closeness across adjacent
    rows give an embedding of the row graph as a subgraph. -/
theorem rowEmbedding {ι α : Type*} [Finite ι] [DecidableEq α]
    (p : ι × Fin 16 → α × Fin 16) (inj : Function.Injective p)
    (edge : ι → ι → Prop) (adj : α → α → Prop)
    (loopless : ∀ i, ¬edge i i)
    (near : ∀ i j, edge i j → ∀ a b,
      (p (i,a)).1 = (p (j,b)).1 ∨ adj (p (i,a)).1 (p (j,b)).1) :
    ∃ f : ι → α, Function.Injective f ∧ ∀ i j, edge i j → adj (f i) (f j) := by
  classical
  let t (i : ι) := Finset.univ.image (fun a : Fin 16 => (p (i,a)).1)
  have hall : ∀ s : Finset ι, s.card ≤ (s.biUnion t).card := by
    intro s
    have sub : ((s ×ˢ (univ : Finset (Fin 16))).image p) ⊆
        (s.biUnion t) ×ˢ (univ : Finset (Fin 16)) := by
      intro x hx
      obtain ⟨⟨i,a⟩, hia, rfl⟩ := Finset.mem_image.mp hx
      exact mem_product.mpr ⟨mem_biUnion.mpr ⟨i, (mem_product.mp hia).1,
        mem_image.mpr ⟨a, mem_univ a, rfl⟩⟩, mem_univ _⟩
    have h := Finset.card_le_card sub
    rw [card_image_of_injective _ inj, card_product, card_product, card_univ,
      Fintype.card_fin] at h
    omega
  obtain ⟨f, hf, hfmem⟩ := (Finset.all_card_le_biUnion_card_iff_existsInjective' t).mp hall
  refine ⟨f, hf, ?_⟩
  intro i j hij
  obtain ⟨a, _, ha⟩ := Finset.mem_image.mp (hfmem i)
  obtain ⟨b, _, hb⟩ := Finset.mem_image.mp (hfmem j)
  have step := near i j hij a b
  rw [ha, hb] at step
  exact step.resolve_left (fun h => loopless i (hf h ▸ hij : edge i i))

/-- Two triangle counts, with at most b spoiled rows and t added gates. -/
theorem cost (v V b t G H : ℕ)
    (budget : b + 16*v ≤ 16*V + 2*t)
    (lossH : H ≤ G + 6*b) (lossG : G + 6*V ≤ H + 6*v + 12*b) :
    H ≤ G + 192*(V-v) + 24*t ∧ G ≤ H + 192*(V-v) + 24*t := by omega

/-- On a coherent assignment, every source occurs. At most the surplus
    occurrences can belong to sources seen at least twice. Multi-source
    ports account for at most twice the excess e in their scope sizes. -/
theorem decode (v V e single multi counts pinned : ℕ)
    (occ : single + 2*multi ≤ counts)
    (scope : counts ≤ V + e) (allSeen : v = single + multi)
    (lost : single ≤ pinned + 2*e) : 2*v ≤ pinned + V + 3*e := by omega

/-- Sum over 16*m coherent assignments. A label can be seen at most m times.
    Mark a distinct port for each label seen. -/
theorem localBudget (v V e b labels events m : ℕ)
    (pos : 0 < m)
    (low : 2*v*(16*m) ≤ events + (V + 3*e)*(16*m))
    (high : events ≤ labels*m) (bad : b + labels ≤ 16*V) :
    b + 32*v ≤ 32*V + 48*e := by
  have inject : 32*v ≤ labels + 16*(V+3*e) := by
    apply le_of_mul_le_mul_right _ pos
    linarith only [low, high]
  omega

#print axioms decode
#print axioms localBudget
#print axioms saturation
#print axioms oneEach
#print axioms rowEmbedding
#print axioms cost
end FamilyCost
