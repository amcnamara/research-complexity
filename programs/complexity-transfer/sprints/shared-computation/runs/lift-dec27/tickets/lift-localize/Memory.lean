import Rows

/-! Width below t as a finite subcube derivation. No width cost for
repeating the same derivation at multiple incoming edges. -/

namespace Localize
open Finset

variable {I M O : Type} {S : Word I → O → Prop} {t : ℕ}

def read (x : Row I M) (y : Table I M) : Word I := fun i => y i (x i)

def Agree (J : Finset I) (a b : Word I) : Prop := ∀ i ∈ J, a i = b i

inductive Fits (S : Word I → O → Prop) (t : ℕ) : Finset I → Word I → Prop
| leaf {J : Finset I} {a} (small : J.card < t) (o : O)
    (valid : ∀ z, Agree J z a → S z o) : Fits S t J a
| cover {J K H : Finset I} {a b c} (small : J.card < t)
    (sub : ∀ z, Agree J z a → Agree K z b ∨ Agree H z c)
    (left : Fits S t K b) (right : Fits S t H c) : Fits S t J a

variable {J K : Finset I} {a b : Word I}

lemma weaken (small : J.card < t) (sub : K ⊆ J)
    (same : Agree K a b) (ok : Fits S t K b) : Fits S t J a :=
  .cover small (fun _ h => .inl (fun i hi => (h i (sub hi)).trans (same i hi))) ok ok

variable [DecidableEq I]

lemma ask (sub : J ⊆ K) (small : K.card < t)
    (done : ∀ z, Agree J z a → Fits S t K z) : Fits S t J a := by
  have aux (n : ℕ) (hn : (K \ J).card ≤ n) : Fits S t J a := by
    induction n generalizing J a with
    | zero =>
      have : J = K := Subset.antisymm sub (sdiff_eq_empty_iff_subset.mp
        (card_eq_zero.mp (Nat.eq_zero_of_le_zero hn)))
      subst J
      exact done a fun _ _ => rfl
    | succ n ih =>
      by_cases h : K ⊆ J
      · have := Subset.antisymm h sub
        subst J
        exact done a fun _ _ => rfl
      obtain ⟨i,hik,hij⟩ := not_subset.mp h
      let extend := fun x : Bool => Function.update a i x
      have sub' := insert_subset hik sub
      have less : (K \ insert i J).card ≤ n := by
        have old := card_sdiff_add_card_eq_card sub
        have new := card_sdiff_add_card_eq_card sub'
        rw [card_insert_of_not_mem hij] at new
        omega
      have both (x : Bool) : Fits S t (insert i J) (extend x) := by
        apply ih sub' _ less
        intro z hz
        apply done
        intro j hj
        have diff : j ≠ i := fun e => hij (e ▸ hj)
        simpa [extend,diff] using hz j (mem_insert_of_mem hj)
      refine .cover ((card_le_card sub).trans_lt small) ?_ (both false) (both true)
      intro z hz
      have ext : Agree (insert i J) z (extend (z i)) := by
        intro j hj
        by_cases e : j = i
        · simp [extend,e]
        · simpa [extend,e] using hz j ((mem_insert.mp hj).resolve_left e)
      cases hi : z i
      · exact .inl (hi ▸ ext)
      · exact .inr (hi ▸ ext)
  exact aux _ le_rfl

/-- Forget entries that are absent from K, then query the new entries.
A single fixed K works for every choice of the new bits. -/
lemma transition (sj : J.card < t) (sk : K.card < t)
    (done : ∀ z, Agree (J ∩ K) z a → Fits S t K z) : Fits S t J a :=
  weaken sj inter_subset_left (fun _ _ => rfl) (ask inter_subset_right sk done)

#print axioms transition
end Localize
