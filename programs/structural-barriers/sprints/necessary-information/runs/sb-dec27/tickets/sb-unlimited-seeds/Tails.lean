import Packing
import Mathlib.Data.Finset.Prod
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! The bin is allowed to depend on the entire word. Only earlier events
in the same fixed bin are required to be determined by the current history. -/
namespace RareTransition
open Finset
variable {I H B : Type} [Fintype I] [DecidableEq I] [Fintype H] [DecidableEq H]

/-- Conditional counts multiply for intersections decided in temporal order. -/
theorem restrict_history (h : I → H) (E T : Finset I) (R : ℕ)
    (rare : ∀ a, (E.filter fun i => h i = a).card * R ≤
      (univ.filter fun i => h i = a).card)
    (past : ∀ i ∈ T, ∀ j, h i = h j → j ∈ T) :
    (T ∩ E).card * R ≤ T.card := by
  rw [card_eq_sum_card_fiberwise (f := h) (t := univ) (fun _ _ => mem_univ _) (s := T ∩ E),
      card_eq_sum_card_fiberwise (f := h) (t := univ) (fun _ _ => mem_univ _) (s := T),
      sum_mul]
  refine sum_le_sum fun a _ => ?_
  by_cases ex : ∃ i ∈ T, h i = a
  · obtain ⟨i,hi,ha⟩ := ex
    have sub : (univ.filter fun j => h j = a) ⊆ T.filter fun j => h j = a := by
      intro j hj
      have e := (mem_filter.mp hj).2
      exact mem_filter.mpr ⟨past i hi j (ha.trans e.symm),e⟩
    exact (Nat.mul_le_mul_right R (card_le_card (filter_subset_filter _
      inter_subset_right))).trans ((rare a).trans (card_le_card sub))
  have empty : ((T ∩ E).filter fun i => h i = a) = ∅ := by
    apply not_nonempty_iff_eq_empty.mp
    rintro ⟨i,hi⟩
    obtain ⟨h₁,h₂⟩ := mem_filter.mp hi
    exact ex ⟨i,(mem_inter.mp h₁).1,h₂⟩
  simp [empty]

def hits (E : ℕ → Finset I) (S : Finset ℕ) :=
  univ.filter fun i => ∀ l ∈ S, i ∈ E l

theorem multiply (k R : ℕ) (E : ℕ → Finset I) (h : ℕ → I → H)
    (rare : ∀ l < k, ∀ a, ((E l).filter fun i => h l i = a).card * R ≤
      (univ.filter fun i => h l i = a).card)
    (past : ∀ l < k, ∀ r < l, ∀ i ∈ E r, ∀ j, h l i = h l j → j ∈ E r)
    (S : Finset ℕ) (hs : S ⊆ range k) :
    (hits E S).card * R^S.card ≤ Fintype.card I := by
  induction S using Finset.strongInductionOn with
  | _ S ih =>
    by_cases ne : S.Nonempty
    · let l := S.max' ne
      have hl : l ∈ S := max'_mem S ne
      have lk := mem_range.mp (hs hl)
      have step : hits E S = hits E (S.erase l) ∩ E l := by
        ext i
        simp only [hits, mem_filter, mem_univ, true_and, mem_inter, mem_erase]
        refine ⟨fun a => ⟨fun r hr => a r hr.2,a l hl⟩,?_⟩
        rintro ⟨a,b⟩ r hr
        by_cases eq : r = l
        · rwa [eq]
        exact a r ⟨eq,hr⟩
      have prior : ∀ i ∈ hits E (S.erase l), ∀ j, h l i = h l j → j ∈ hits E (S.erase l) := by
        intro i hi j eq
        refine mem_filter.mpr ⟨mem_univ _,fun r hr => ?_⟩
        have hrlt := lt_of_le_of_ne (le_max' S r (mem_erase.mp hr).2) (mem_erase.mp hr).1
        exact past l lk r hrlt i ((mem_filter.mp hi).2 r hr) j eq
      rw [step, ← card_erase_add_one hl, pow_succ', ← mul_assoc]
      exact (Nat.mul_le_mul_right _ (restrict_history _ _ _ R (rare l lk) prior)).trans
        (ih (S.erase l) (erase_ssubset hl) ((erase_subset l S).trans hs))
    simp [not_nonempty_iff_eq_empty.mp ne,hits]

variable [Fintype B] [DecidableEq B]

/-- Events at k/4 or more levels in an arbitrarily selected bin.
This uses the weaker rate 2^(-18) from the proof. -/
theorem bins (k : ℕ) (hk : 16 ≤ k) (nb : Fintype.card B ≤ 2^k+1)
    (E : B → ℕ → Finset I) (h : B → ℕ → I → H)
    (rare : ∀ b, ∀ l < k, ∀ a, ((E b l).filter fun i => h b l i = a).card * 2^18 ≤
      (univ.filter fun i => h b l i = a).card)
    (past : ∀ b, ∀ l < k, ∀ r < l, ∀ i ∈ E b r, ∀ j, h b l i = h b l j → j ∈ E b r)
    (choose : I → B) :
    32 * (∑ i, ((range k).filter fun l => i ∈ E (choose i) l).card)
      ≤ 9 * Fintype.card I * k := by
  let S := fun i => (range k).filter fun l => i ∈ E (choose i) l
  let M := univ.filter fun i => k ≤ 4*(S i).card
  let Z := (univ : Finset B) ×ˢ (range k).powerset
  let key := fun i => (choose i,S i)
  let K := 2^(2*k+1)
  have zc : Z.card ≤ K := by
    simp only [Z,card_product,card_univ,card_powerset,card_range]
    have pos : 0 < 2^k := by positivity
    have n : Fintype.card B ≤ 2^(k+1) := by rw [pow_succ]; omega
    simpa [K,← pow_add,show k+1+k = 2*k+1 by omega] using Nat.mul_le_mul_right (2^k) n
  have small : M.card * 32 ≤ Fintype.card I := by
    apply Nat.le_of_mul_le_mul_right (c := K) _ (by unfold K; positivity)
    have maps : Set.MapsTo key ↑M ↑Z := fun _ _ =>
      mem_product.mpr ⟨mem_univ _,mem_powerset.mpr (filter_subset _ _)⟩
    rw [card_eq_sum_card_fiberwise maps, sum_mul, sum_mul]
    calc
      _ ≤ ∑ _z ∈ Z, Fintype.card I := by
        apply sum_le_sum
        rintro ⟨b,A⟩ ha
        let W := M.filter fun i => key i = (b,A)
        change W.card * 32 * K ≤ _
        by_cases ne : W.Nonempty
        · obtain ⟨i,hi⟩ := ne
          have size := (mem_filter.mp (mem_filter.mp hi).1).2
          have ks : S i = A := congrArg Prod.snd (mem_filter.mp hi).2
          rw [ks] at size
          have sub : W ⊆ hits (E b) A := by
            intro x hx
            have eq := (mem_filter.mp hx).2
            have kb : choose x = b := congrArg Prod.fst eq
            have ka : S x = A := congrArg Prod.snd eq
            refine mem_filter.mpr ⟨mem_univ _,fun l hl => ?_⟩
            rw [← ka] at hl
            rw [← kb]
            exact (mem_filter.mp hl).2
          have scale : 32*K ≤ (2^18)^A.card := by
            unfold K
            rw [show (32 : ℕ) = 2^5 by decide,← pow_add,← pow_mul]
            exact Nat.pow_le_pow_right (by decide) (by omega)
          rw [mul_assoc]
          exact (Nat.mul_le_mul (card_le_card sub) scale).trans (multiply k _ _ _
            (rare b) (past b) A (mem_powerset.mp (mem_product.mp ha).2))
        simp [not_nonempty_iff_eq_empty.mp ne]
      _ = Fintype.card I * Z.card := by simp [mul_comm]
      _ ≤ _ := Nat.mul_le_mul_left _ zc
  change 32 * (∑ i, (S i).card) ≤ _
  have avg : 4 * (∑ i, (S i).card) ≤ Fintype.card I * k + M.card * (4*k) := by
    rw [mul_sum]
    calc
      _ ≤ ∑ i, (k + if i ∈ M then 4*k else 0) := by
        apply sum_le_sum
        intro i _
        have ub : (S i).card ≤ k := (card_filter_le _ _).trans_eq (card_range _)
        split
        · omega
        next notm =>
          have nm : ¬k ≤ 4*(S i).card := fun p => notm (mem_filter.mpr ⟨mem_univ _,p⟩)
          omega
      _ = _ := by rw [sum_add_distrib, sum_ite_mem]; simp
  linarith only [avg, Nat.mul_le_mul_right k small]

#print axioms multiply
#print axioms bins
end RareTransition
