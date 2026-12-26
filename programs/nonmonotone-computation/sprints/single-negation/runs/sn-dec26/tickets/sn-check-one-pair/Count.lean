import Mathlib.Data.Fintype.BigOperators

/- The cut may depend on the group. Overwriting k forced edge values
   encodes k arbitrary bits for free once that group is recorded. -/
namespace OnePairCount

variable {E C : Type} {k : ℕ}

noncomputable def writeBits (sel : Fin k ↪ E) (w : E → Bool) (s : Fin k → Bool) (e : E) :
    Bool := by
  classical
  exact if h : ∃ i, sel i = e then s h.choose else w e

theorem readBit (sel : Fin k ↪ E) (w : E → Bool) (s : Fin k → Bool) (i : Fin k) :
    writeBits sel w s (sel i) = s i := by
  have h : ∃ j, sel j = sel i := ⟨i, rfl⟩
  unfold writeBits
  rw [dif_pos h, sel.injective h.choose_spec]

theorem bound [Fintype E] [Fintype C] (group : (E → Bool) → C)
    (sel : C → (Fin k ↪ E))
    (fixed : ∀ w v, group w = group v → ∀ i, w (sel (group w) i) = v (sel (group w) i)) :
    2^k ≤ Fintype.card C := by
  classical
  let encode : (E → Bool) × (Fin k → Bool) → C × (E → Bool) :=
    fun z => (group z.1, writeBits (sel (group z.1)) z.1 z.2)
  have inj : Function.Injective encode := by
    rintro ⟨w,s⟩ ⟨v,t⟩ h
    have eq : group w = group v := congrArg Prod.fst h
    have same : writeBits (sel (group w)) w s = writeBits (sel (group v)) v t :=
      congrArg Prod.snd h
    rw [← eq] at same
    apply Prod.ext
    · show w = v
      funext e
      by_cases he : ∃ i, sel (group w) i = e
      · obtain ⟨i,rfl⟩ := he
        exact fixed w v eq i
      · have hj := congrFun same e
        unfold writeBits at hj
        rwa [dif_neg he, dif_neg he] at hj
    · show s = t
      funext i
      have hj := congrFun same (sel (group w) i)
      rwa [readBit, readBit] at hj
  have h := Fintype.card_le_of_injective encode inj
  rw [Fintype.card_prod, Fintype.card_prod, Nat.mul_comm (Fintype.card (E → Bool))] at h
  have hc := Nat.le_of_mul_le_mul_right h (Fintype.card_pos : 0 < Fintype.card (E → Bool))
  simpa only [Fintype.card_fun, Fintype.card_bool, Fintype.card_fin] using hc

-- Use one reference inside per group, even when each member chose a
-- different cut. The far vertex has to come from the new exterior.
theorem splices {V : Type} [Fintype E] [Fintype C]
    (group : (E → Bool) → C) (sel : C → (Fin k ↪ E))
    (ref : C → E → Bool) (ends : C → Fin k → V × V)
    (inside : C → V → Prop) (outside : (E → Bool) → V → Prop)
    (cut : ∀ c i, inside c (ends c i).1 ∧ ¬inside c (ends c i).2)
    (occupied : ∀ c w, group w = c → ∀ x, inside c x ∨ outside w x)
    (agree : ∀ c w, group w = c → ∀ i,
      inside c (ends c i).1 → outside w (ends c i).2 → w (sel c i) = ref c (sel c i)) :
    2^k ≤ Fintype.card C := by
  have recover (c : C) (w : E → Bool) (hw : group w = c) (i : Fin k) :
      w (sel c i) = ref c (sel c i) :=
    agree c w hw i (cut c i).1 ((occupied c w hw _).resolve_left (cut c i).2)
  apply bound group sel
  intro w v eq i
  exact (recover _ w rfl i).trans (recover _ v eq.symm i).symm

theorem price {n b r k : ℕ} (large : 2*n+1 ≤ k)
    (groupCount : 2^(k+k) ≤ (b*r)*2^n) (small : b < 2^(n+1)) :
    2^k < r := by
  by_contra h
  have le : r ≤ 2^k := Nat.le_of_not_gt h
  have impossible : (2:ℕ)^(k+k) < 2^(k+k) := calc
    2^(k+k) ≤ (b*r)*2^n := groupCount
    _ ≤ (b*2^k)*2^n := Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ le)
    _ < (2^(n+1)*2^k)*2^n :=
      Nat.mul_lt_mul_of_pos_right (Nat.mul_lt_mul_of_pos_right small
        (Nat.pow_pos (by decide))) (Nat.pow_pos (by decide))
    _ = 2^(n+1+k+n) := by rw [pow_add _ (n+1+k), pow_add _ (n+1)]
    _ ≤ 2^(k+k) := Nat.pow_le_pow_right (by decide) (by omega)
  exact Nat.lt_irrefl _ impossible

theorem graphConstants :
    (17:ℕ)^8 < 2*16^8 ∧ 32*4^2 < 27^2 ∧ 20^60 < 2^20*19^57 := by decide

#print axioms readBit
#print axioms bound
#print axioms splices
#print axioms price
#print axioms graphConstants
end OnePairCount
