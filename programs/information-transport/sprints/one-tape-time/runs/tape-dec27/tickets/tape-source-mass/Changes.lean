import Finite

/-!
A mask is coded by its first bit and the input coordinates where
membership changes. The code is independent of the transition relation.
-/
namespace Transport
open Adaptive Finset
open scoped Classical
noncomputable section
variable {N T t : ℕ} {Z Q : Type}

def onBit (J : Finset (Fin N)) (j : ℕ) : Bool :=
  decide (∃ i ∈ J, i.val = j)

theorem onBit_iff (J : Finset (Fin N)) (j : Fin N) :
    onBit J j.val = true ↔ j ∈ J := by
  simp [onBit,Fin.ext_iff.symm]

def breaks (J : Finset (Fin N)) := flips (N-1) (onBit J) true

def library (N t : ℕ) :=
  univ.filter fun J : Finset (Fin N) => (breaks J).card ≤ t

private def book (N t : ℕ) (s : Finset ℕ) (j : Fin t) : Fin (N+1) :=
  if h : j.val < s.card then clip N (s.equivFin.symm ⟨j.val,h⟩).val else clip N N

private theorem book_spec (s : Finset ℕ) (h : s.card ≤ t) (lt : ∀ i ∈ s, i < N)
    (i : ℕ) : i ∈ s ↔ i < N ∧ ∃ j, (book N t s j).val = i := by
  constructor
  · intro hi
    let j := s.equivFin ⟨i,hi⟩
    refine ⟨lt i hi,⟨j.val,j.isLt.trans_le h⟩,?_⟩
    simp only [book,dif_pos j.isLt,Fin.eta,j,Equiv.symm_apply_apply,clip,min_eq_right (lt i hi).le]
  · rintro ⟨hi,j,e⟩
    unfold book at e
    split at e
    · rename_i hj
      let v := s.equivFin.symm ⟨j.val,hj⟩
      have eq : min N v.val = i := e
      rw [min_eq_right (lt _ v.property).le] at eq
      exact eq ▸ v.property
    · simp [clip] at e
      omega

theorem librarySize (N t : ℕ) : (library N t).card ≤ 2 * (N+1)^t := by
  let encode (J : ↥(library N t)) := (onBit J.val 0,book N t (breaks J.val))
  have spec (J : ↥(library N t)) (i : ℕ) :
      i ∈ breaks J.val ↔ i < N ∧ ∃ j, ((encode J).2 j).val = i :=
    book_spec _ (mem_filter.mp J.property).2 (fun i hi => by
      have : i < N-1 := flip_lt _ _ i hi
      omega) i
  have inj : Function.Injective encode := by
    intro J K he
    have sameSet : breaks J.val = breaks K.val := by
      ext i
      rw [spec J i,spec K i,he]
    have h := same (show onBit J.val 0 = onBit K.val 0 from congrArg Prod.fst he) sameSet
    apply Subtype.ext
    ext i
    rw [← onBit_iff,← onBit_iff K.val]
    exact h _ (by omega)
  simpa only [Fintype.card_coe,Fintype.card_prod,Fintype.card_fun,Fintype.card_fin,
    Fintype.card_bool] using Fintype.card_le_of_injective encode inj

variable {M : Machine Q} {x : Word N} {a : Adaptive.Path Q} {c : Paint Z}

private theorem ofFlip {R : Type} {g : ℕ → R} {z : R} {i : ℕ} (h : i ∈ flips T g z) :
    ¬(g i = z ↔ g (i+1) = z) := (mem_filter.mp h).2

/-- Even repeated reads of a single symbol can only place a switch
between consecutive consumed positions at a port with that cursor. -/
theorem changePrice (r : Full M x T a) (c : Paint Z) (u : Finset Z) :
    (breaks (u.biUnion (part T N c a))).card ≤
      ∑ z ∈ u, (flips T (task c a) z).card := by
  let g := task c a
  let J := u.biUnion (part T N c a)
  have owner {i : Fin N} {s : ℕ} (hs : s < T) (hi : Takes a s i.val) :
      onBit J i.val = true ↔ g s ∈ u := by
    rw [onBit_iff]
    constructor
    · intro h
      obtain ⟨z,hz,hj⟩ := mem_biUnion.mp h
      obtain ⟨v,hv,ht,e⟩ := inPart.mp hj
      have eq := r.1.unique hs hv hi ht
      subst v
      exact (show g s = z from e).symm ▸ hz
    · intro h
      exact mem_biUnion.mpr ⟨_,h,inPart.mpr ⟨s,hs,hi,rfl⟩⟩
  let atCursor := fun v => a.p (v+1) - 1
  let R := u.biUnion (flips T g)
  have sub : breaks J ⊆ R.image atCursor := by
    intro i hi
    have bound : i < N-1 := flip_lt _ _ i hi
    have ne : ¬(onBit J i = true ↔ onBit J (i+1) = true) := ofFlip hi
    obtain ⟨s,hs,hsi⟩ := r.taken ⟨i,by omega⟩
    obtain ⟨v,hv,hvi⟩ := r.taken ⟨i+1,by omega⟩
    have left : a.p (s+1) = i+1 := hsi.2
    have right : a.p v = i+1 := hvi.1
    have st : s < v := by
      apply lt_of_not_ge
      intro h
      have := r.1.mono h hs.le
      have : a.p s = i := hsi.1
      omega
    apply Classical.byContradiction
    intro none
    have sameSide (j : ℕ) (lo : s ≤ j) (up : j ≤ v) : g s ∈ u ↔ g j ∈ u := by
      induction j with
      | zero => rw [show s = 0 by omega]
      | succ j ih =>
        by_cases e : s = j+1
        · rw [e]
        have stay (z : Z) (hz : z ∈ u) : g j = z ↔ g (j+1) = z := by
          apply Classical.byContradiction
          intro h
          have hit : j ∈ R := mem_biUnion.mpr
            ⟨z,hz,atFlip (by omega) h⟩
          apply none
          refine mem_image.mpr ⟨j,hit,?_⟩
          have l := r.1.mono (show s+1 ≤ j+1 by omega) (up.trans hv.le)
          have b := r.1.mono up hv.le
          unfold atCursor
          omega
        apply (ih (by omega) (by omega)).trans
        exact ⟨fun h => ((stay _ h).mp rfl).symm ▸ h,
          fun h => ((stay _ h).mpr rfl).symm ▸ h⟩
    exact ne ((owner hs hsi).trans ((sameSide v st.le le_rfl).trans (owner hv hvi).symm))
  exact (card_le_card sub).trans (card_image_le.trans card_biUnion_le)

end
end Transport

#print axioms Transport.librarySize
#print axioms Transport.changePrice
