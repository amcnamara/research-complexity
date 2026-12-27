import Sampling

/-! Uniform public coins. Only one group needs to be identified for a
double difference. For larger supports fix three positions before the seed. -/
namespace Critical
open Finset RareTransition
variable {I : Type} [DecidableEq I] [Fintype I]

def check (G : Finset I) (σ : Equiv.Perm I) (x : Word I) :=
  (∑ a ∈ G, (x (σ.symm a)).toNat) % 2

theorem collision (G : Finset I) (σ : Equiv.Perm I) (x y : Word I)
    (pass : check G σ x = check G σ y)
    (meet : ((diff x y).image σ ∩ G).Nonempty) :
    2 ≤ ((diff x y).image σ ∩ G).card := by
  by_contra! small
  have eq : ((diff x y).image σ ∩ G).card = 1 := by have := meet.card_pos; omega
  obtain ⟨a,ha⟩ := card_eq_one.mp eq
  have mem : a ∈ (diff x y).image σ ∩ G := by rw [ha]; simp
  obtain ⟨inD,inG⟩ := mem_inter.mp mem
  have ne : x (σ.symm a) ≠ y (σ.symm a) := by
    obtain ⟨z,hz,rfl⟩ := mem_image.mp inD
    simpa [diff] using hz
  have same : ∑ b ∈ G.erase a, (x (σ.symm b)).toNat =
      ∑ b ∈ G.erase a, (y (σ.symm b)).toNat := by
    refine sum_congr rfl fun b hb => congrArg Bool.toNat ?_
    by_contra h
    have bad : b ∈ (diff x y).image σ ∩ G := mem_inter.mpr
      ⟨mem_image.mpr ⟨σ.symm b, mem_filter.mpr ⟨mem_univ _,h⟩,
        σ.apply_symm_apply b⟩,(mem_erase.mp hb).2⟩
    rw [ha] at bad
    exact (mem_erase.mp hb).1 (mem_singleton.mp bad)
  unfold check at pass
  rw [← sum_erase_add _ _ inG, ← sum_erase_add G (fun b => (y (σ.symm b)).toNat) inG,
      same] at pass
  cases hx : x (σ.symm a) <;> cases hy : y (σ.symm a) <;>
    simp [hx,hy] at ne pass <;> omega

theorem pair (D : Finset I) (L : Finset (Finset I)) (g : ℕ)
    (sz : ∀ G ∈ L, G.card ≤ g) (two : D.card = 2) :
    (L.biUnion (intoSlots D)).card * (Fintype.card I)^2 ≤
      Fintype.card (Equiv.Perm I) * (L.card * g^2) := by
  refine (Nat.mul_le_mul_right _ card_biUnion_le).trans ?_
  rw [sum_mul]
  refine (sum_le_card_nsmul _ _ (Fintype.card (Equiv.Perm I) * g^2) ?_).trans_eq
    (by simp; ring)
  intro G hG
  have a := sample D G
  rw [two] at a
  exact a.trans (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (sz G hG) _))

/-- The conclusion is the fraction of bad seeds times n², with the
denominator cleared. W may be any subset of accepting seeds. -/
theorem false_accept (x y : Word I) (ne : x ≠ y) (L : Finset (Finset I))
    (W : Finset (Equiv.Perm I)) (g limit : ℕ)
    (outside : ∀ σ ∈ W, (diff x y).image σ ⊆ L.biUnion id)
    (parities : ∀ σ ∈ W, ∀ G ∈ L, check G σ x = check G σ y)
    (sz : ∀ G ∈ L, G.card ≤ g)
    (pairs : L.card * g^2 ≤ limit)
    (triples : (L.biUnion id).card^3 ≤ Fintype.card I * limit) :
    W.card * (Fintype.card I)^2 ≤ Fintype.card (Equiv.Perm I) * limit := by
  let D := diff x y
  obtain ⟨z,hz⟩ : ∃ z, x z ≠ y z := Function.ne_iff.mp ne
  have pos : 0 < Fintype.card I := Fintype.card_pos_iff.mpr ⟨z⟩
  by_cases big : 3 ≤ D.card
  · obtain ⟨T,sub,three⟩ := exists_subset_card_eq big
    have sw : W ⊆ intoSlots T (L.biUnion id) := by
      intro σ mem
      exact mem_filter.mpr ⟨mem_univ _, (show T.image σ ⊆ D.image σ from image_mono σ sub).trans (outside σ mem)⟩
    have a := sample T (L.biUnion id)
    rw [three] at a
    apply Nat.le_of_mul_le_mul_right (c := Fintype.card I) _ pos
    calc
      _ = W.card * (Fintype.card I)^3 := by ring
      _ ≤ _ := (Nat.mul_le_mul_right _ (card_le_card sw)).trans
        (a.trans (Nat.mul_le_mul_left _ triples))
      _ = _ := by ring
  by_cases empty : W.Nonempty
  case neg => simp [not_nonempty_iff_eq_empty.mp empty]
  have same (σ) (hw : σ ∈ W) : D.card = 2 ∧ σ ∈ L.biUnion (intoSlots D) := by
    have h : σ z ∈ (diff x y).image σ :=
      mem_image.mpr ⟨z,mem_filter.mpr ⟨mem_univ _,hz⟩,rfl⟩
    obtain ⟨G,gL,gz⟩ := mem_biUnion.mp (outside σ hw h)
    have lo := collision G σ x y (parities σ hw G gL) ⟨_,mem_inter.mpr ⟨h,gz⟩⟩
    have up : (D.image σ).card ≤ 2 := by
      rw [card_image_of_injective _ σ.injective]
      omega
    have contained : D.image σ ∩ G = D.image σ :=
      eq_of_subset_of_card_le inter_subset_left (up.trans lo)
    have two : D.card = 2 := by
      change 2 ≤ (D.image σ ∩ G).card at lo
      rw [contained,card_image_of_injective _ σ.injective] at lo
      omega
    exact ⟨two,mem_biUnion.mpr ⟨G,gL,mem_filter.mpr
      ⟨mem_univ _,fun _ hh => (mem_inter.mp (contained.symm ▸ hh : _ ∈ D.image σ ∩ G)).2⟩⟩⟩
  have sub : W ⊆ L.biUnion (intoSlots D) := fun σ hw => (same σ hw).2
  obtain ⟨σ,hw⟩ := empty
  exact (Nat.mul_le_mul_right _ (card_le_card sub)).trans
    ((pair D L g sz (same σ hw).1).trans (Nat.mul_le_mul_left _ pairs))

#print axioms false_accept
end Critical
