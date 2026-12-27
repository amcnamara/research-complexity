import Deadline

/-! Simultaneous coverage for one sampled list of independent donor tables. -/
namespace Transport
open Adaptive Finset
open scoped Classical
noncomputable section

variable {A C : Type} [Fintype A] [Fintype C] {r k m N D : ℕ}

/-- The probability of a hit in each of a fixed set of slots. -/
theorem fixedSlots (bad : A → Prop) (few : #{x | bad x} * m ≤ Fintype.card A)
    (s : Finset (Fin r)) :
    #{f : Fin r → A | ∀ i ∈ s, bad (f i)} * m^s.card ≤ Fintype.card (Fin r → A) := by
  let B := univ.filter bad
  let H := univ.filter fun f : Fin r → A => ∀ i ∈ s, bad (f i)
  let cut : ↥H → (↥s → ↥B) × (↥(sᶜ) → A) := fun f =>
    (fun i => ⟨f.val i.val, mem_filter.mpr
      ⟨mem_univ _, (mem_filter.mp f.property).2 _ i.property⟩⟩, fun j => f.val j.val)
  have inj : Function.Injective cut := by
    intro f g eq
    apply Subtype.ext
    funext i
    by_cases h : i ∈ s
    · exact congrArg Subtype.val (congrFun (congrArg Prod.fst eq) ⟨i,h⟩)
    · exact congrFun (congrArg Prod.snd eq) ⟨i,mem_compl.mpr h⟩
  have le := Fintype.card_le_of_injective cut inj
  simp only [Fintype.card_prod, Fintype.card_fun, Fintype.card_coe] at le
  have e := card_compl_add_card s
  rw [Fintype.card_fin] at e
  change H.card * m^s.card ≤ _
  apply (Nat.mul_le_mul_right _ le).trans
  rw [mul_right_comm, ← mul_pow, Fintype.card_fun, Fintype.card_fin]
  apply (Nat.mul_le_mul_right _ (Nat.pow_le_pow_left few s.card)).trans
  rw [← pow_add, add_comm, e]

def misses (bad : C → A → Prop) (r k : ℕ) :=
  univ.filter fun f : Fin r → A => ∃ c, k ≤ #{i | bad c (f i)}

/-- A missed list has a challenge and a set of k distinct hit positions. -/
theorem listCount (bad : C → A → Prop)
    (few : ∀ c, #{x | bad c x} * m ≤ Fintype.card A) (r k : ℕ) :
    (misses bad r k).card * m^k ≤
      Fintype.card C * r^k * Fintype.card (Fin r → A) := by
  let P := powersetCard k (univ : Finset (Fin r))
  let pairs := (univ : Finset C) ×ˢ P
  let H (z : C × Finset (Fin r)) :=
    univ.filter fun f : Fin r → A => ∀ i ∈ z.2, bad z.1 (f i)
  have sub : misses bad r k ⊆ pairs.biUnion H := by
    intro f hf
    obtain ⟨c,h⟩ := (mem_filter.mp hf).2
    obtain ⟨s,sm,eq⟩ := exists_subset_card_eq h
    exact mem_biUnion.mpr ⟨(c,s),mem_product.mpr ⟨mem_univ _,
      mem_powersetCard.mpr ⟨subset_univ _,eq⟩⟩,mem_filter.mpr
        ⟨mem_univ _,fun i hi => (mem_filter.mp (sm hi)).2⟩⟩
  apply (Nat.mul_le_mul_right _ ((card_le_card sub).trans card_biUnion_le)).trans
  rw [sum_mul]
  have le : pairs.card ≤ Fintype.card C * r^k := by
    simp only [pairs, P, card_product, card_powersetCard, card_univ, Fintype.card_fin]
    exact Nat.mul_le_mul_left _ (Nat.choose_le_pow _ _)
  apply le_trans _ (Nat.mul_le_mul_right _ le)
  rw [← sum_const_nat (s := pairs) (m := Fintype.card (Fin r → A))
    (f := fun _ => Fintype.card (Fin r → A)) (fun _ _ => rfl)]
  apply sum_le_sum
  intro z hz
  have eq : z.2.card = k := (mem_powersetCard.mp (mem_product.mp hz).2).2
  rw [← eq]
  exact fixedSlots _ (few z.1) z.2

theorem publicList (bad : C → A → Prop)
    (few : ∀ c, #{x | bad c x} * 2^(128*D) ≤ Fintype.card A)
    (challenges : Fintype.card C ≤ 2^(74*N^2))
    (length : r ≤ 2^(34*D)) (many : N^2 ≤ D*k) :
    (misses bad r k).card * 2^(20*N^2) ≤ Fintype.card (Fin r → A) := by
  have total : 2^(20*N^2) * (Fintype.card C * r^k) ≤ (2^(128*D))^k := by
    apply (Nat.mul_le_mul_left _ (Nat.mul_le_mul challenges
      (Nat.pow_le_pow_left length k))).trans
    rw [← pow_mul, ← pow_add, ← pow_add, ← pow_mul]
    apply Nat.pow_le_pow_right (by decide)
    linarith only [many]
  apply Nat.le_of_mul_le_mul_right _ (show 0 < (2^(128*D))^k by positivity)
  rw [mul_right_comm]
  apply (Nat.mul_le_mul_right _ (listCount bad few r k)).trans
  rw [mul_comm _ (2^(20*N^2)), ← mul_assoc, mul_comm (Fintype.card (Fin r → A))]
  exact Nat.mul_le_mul_right _ total

/-- Label all N states, including unused ones. -/
abbrev Code (N : ℕ) :=
  Fin N × (Fin N → Prop) ×
    ((Fin N × Option Bool × Bool × Fin N × Bool × Bool × Option Bool) → Prop)

def machine (c : Code N) : Machine (Fin N) :=
  ⟨c.1, c.2.1, fun q x old p new adv dir => c.2.2 (q,x,old,p,new,adv,dir)⟩

theorem codeCount : Fintype.card (Code N) ≤ 2^(74*N^2) := by
  simp only [Code, Fintype.card_prod, Fintype.card_fun, Fintype.card_fin,
    Fintype.card_option, Fintype.card_bool, Fintype.card_prop]
  apply (Nat.mul_le_mul_right _ (Nat.lt_two_pow_self (n := N)).le).trans
  simp only [← pow_mul, ← pow_add]
  apply Nat.pow_le_pow_right (by decide)
  have h := Nat.le_self_pow (by decide : 2 ≠ 0) N
  linarith only [h]

def caught {n : ℕ} (m L : ℕ) (I : Finset (Word (2^n)))
    (c : Code (2^n)) (y : ↥I) : Prop :=
  (∀ x, fast (machine c) L x → x ∈ yes (ordinary n) m) ∧ fast (machine c) L y.val

/-- Draw the entire list first. A failure means that some deadline-sound
labeled relation can accept at least k of its r entries by the deadline. -/
theorem deadlineList (n m : ℕ) (hn : 8 ≤ n)
    (lo : 2097152*n^3 ≤ m) (hi : 64*n*m ≤ 2^n) :
    let b := rowWidth n m (Nat.log 2 (roundCount n m))
    ∃ I : Finset (Word (2^n)), I.Nonempty ∧ I ⊆ yes (ordinary n) m ∧
      ∀ D L r k : ℕ, n ≤ D → 4096*D ≤ b → 4096*D*L ≤ 2^n*b →
        r ≤ 2^(34*D) → (2^n)^2 ≤ D*k →
        (misses (caught m L I) r k).card * 2^(20*(2^n)^2) ≤
          Fintype.card (Fin r → ↥I) := by
  intro b
  obtain ⟨I, ne, ys, tail⟩ := deadlineSource n m hn lo hi
  refine ⟨I, ne, ys, ?_⟩
  intro d l len hits nd fit time short many
  apply publicList _ _ codeCount short many
  intro c
  by_cases snd : ∀ x, fast (machine c) l x → x ∈ yes (ordinary n) m
  · have f := tail d l nd fit time _ (machine c) (Fintype.card_fin _).le snd
    rw [Fintype.card_coe]
    refine (Nat.mul_le_mul_right _ ?_).trans f
    apply card_le_card_of_injOn Subtype.val
    · intro x hx
      exact mem_filter.mpr ⟨x.property, (mem_filter.mp hx).2.2⟩
    · exact fun _ _ _ _ eq => Subtype.ext eq
  · simp [caught,snd]

end
end Transport

#print axioms Transport.fixedSlots
#print axioms Transport.listCount
#print axioms Transport.publicList
#print axioms Transport.codeCount
#print axioms Transport.deadlineList
