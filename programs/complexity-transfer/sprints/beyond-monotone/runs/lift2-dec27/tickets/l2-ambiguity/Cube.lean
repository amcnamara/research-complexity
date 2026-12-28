import Mathlib.Data.Finset.Card

/- A surviving subcube subset of order at most `2 ^ h` has some point
   with at most h distinct one-coordinate changes remaining inside. -/
namespace TruePairs

variable {V I : Type} [DecidableEq I] (word : V → I → Bool)

def Degree (S : Finset V) (v : V) (j : ℕ) : Prop :=
  ∃ T : Finset I, j ≤ T.card ∧ ∀ i ∈ T, ∃ u ∈ S,
    word v i ≠ word u i ∧ ∀ k, k ≠ i → word v k = word u k

theorem cube_size (j : ℕ) (S : Finset V) (hn : S.Nonempty)
    (hd : ∀ v ∈ S, Degree word S v j) : 2 ^ j ≤ S.card := by
  induction j generalizing S with
  | zero => exact Finset.card_pos.mpr hn
  | succ j ih =>
    obtain ⟨v,hv⟩ := hn
    obtain ⟨T,ht,hT⟩ := hd v hv
    obtain ⟨i,hi⟩ := Finset.card_pos.mp (show 0 < T.card by omega)
    obtain ⟨u,hu,ne,_⟩ := hT i hi
    have part (q : Bool → Prop) [DecidablePred q]
        (w : V) (hw : w ∈ S) (hq : q (word w i)) :
        2 ^ j ≤ (S.filter fun x => q (word x i)).card := by
      apply ih _ ⟨w, Finset.mem_filter.mpr ⟨hw,hq⟩⟩
      intro x hx
      obtain ⟨hx,hqx⟩ := Finset.mem_filter.mp hx
      obtain ⟨R,hr,hR⟩ := hd x hx
      refine ⟨R.erase i, ?_, ?_⟩
      · exact le_trans (Nat.le_sub_one_of_lt hr) (Finset.pred_card_le_card_erase)
      · intro k hk
        obtain ⟨hki,hk⟩ := Finset.mem_erase.mp hk
        obtain ⟨y,hy,hxy,he⟩ := hR k hk
        exact ⟨y,Finset.mem_filter.mpr ⟨hy,he i (Ne.symm hki) ▸ hqx⟩,hxy,he⟩
    have left := part (fun b => word v i = b) v hv rfl
    have right := part (fun b => ¬word v i = b) u hu ne
    have bound := Nat.add_le_add left right
    rw [Finset.filter_card_add_filter_neg_card_eq_card] at bound
    rw [Nat.pow_succ, Nat.mul_two]
    exact bound

theorem low_degree (h : ℕ) (S : Finset V) (hn : S.Nonempty)
    (hs : S.card ≤ 2 ^ h) : ∃ v ∈ S, ¬ Degree word S v (h+1) := by
  by_contra bad
  have all : ∀ v ∈ S, Degree word S v (h+1) := by
    intro v hv
    exact Classical.byContradiction (fun nh => bad ⟨v,hv,nh⟩)
  have upper := le_trans (cube_size word (h+1) S hn all) hs
  have pos : 0 < (2 : ℕ) ^ h := Nat.pow_pos (by decide)
  rw [Nat.pow_succ, Nat.mul_two] at upper
  omega

#print axioms cube_size
#print axioms low_degree
end TruePairs
