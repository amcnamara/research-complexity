import Projections

/- Flat covers can overlap arbitrarily. Their sets are represented by membership
and the crossing axiom for rectangles. The lower argument follows TRACE's
private words, applied directly to flat covers and the projected row space. -/
namespace ProjectionGap.Price
noncomputable section
open scoped Classical

variable {V K I J L : Type}
abbrev Tables (V : Type) := V → Bit → Bool
abbrev Tag (U : K → Finset V) := Σ c, (U c → Bit)

structure Flat (D : AddSubgroup (V → Bit)) (U : K → Finset V)
    (bad : K → V → Bool) (L : Type) where
  label : L → K
  mem : L → D → Tables V → Prop
  covers : ∀ x y, ∃ l, mem l x y
  cross : ∀ l x y w z, mem l x y → mem l w z → mem l w y
  valid : ∀ l x y, mem l x y → ∀ v ∈ U (label l), y v (x.val v) = bad (label l) v

def canonical (D : AddSubgroup (V → Bit)) (U : K → Finset V)
    (bad : K → V → Bool) (unsat : ∀ z : V → Bool, ∃ c, ∀ v ∈ U c, z v = bad c v) :
    Flat D U bad (Tag U) where
  label t := t.1
  mem t x y := (∀ i : U t.1, x.val i.val = t.2 i) ∧
    ∀ i : U t.1, y i.val (t.2 i) = bad t.1 i.val
  covers x y := by
    obtain ⟨c,hc⟩ := unsat (fun v => y v (x.val v))
    exact ⟨⟨c,fun i => x.val i.val⟩, fun _ => rfl, fun i => hc i.val i.property⟩
  cross _ _ _ _ _ p q := ⟨q.1,p.2⟩
  valid t x y h v hv := by
    rw [show x.val v = t.2 ⟨v,hv⟩ from h.1 ⟨v,hv⟩]
    exact h.2 ⟨v,hv⟩

theorem count [Fintype K] (U : K → Finset V) (triple : ∀ k, (U k).card = 3) :
    Fintype.card (Tag U) = 8 * Fintype.card K := by
  unfold Tag
  rw [Fintype.card_sigma]
  simp [Fintype.card_fun, Bit, ZMod.card, triple, Nat.mul_comm]

variable [Fintype J] [Nonempty J] [Fintype I] [Fintype K]

theorem lower [Fintype L] (f : I × J ↪ V) (C : AddSubgroup (I → Bit))
    {s : ℕ} (hc : projects C s) (hs : 3 < (s+1)*Fintype.card J)
    (U : K → Finset V) (triple : ∀ k, (U k).card = 3)
    (bad priv : K → V → Bool)
    (unique : ∀ c d, (∀ v ∈ U d, priv c v = bad d v) ↔ d = c)
    (D : Flat (rows f C) U bad L) : 8 * Fintype.card K ≤ Fintype.card L := by
  have existsRow (t : Tag U) : ∃ x : rows f C, ∀ i : U t.1, x.val i.val = t.2 i := by
    let z (v : V) := if h : v ∈ U t.1 then t.2 ⟨v,h⟩ else 0
    obtain ⟨x,hx,agree⟩ := realize f C hc (U t.1) (by rw [triple]; exact hs) z
    refine ⟨⟨x,hx⟩,fun i => ?_⟩
    change x i.val = _
    rw [agree i.val i.property]
    simp [z,i.property]
  choose row has using existsRow
  let col (t : Tag U) (v : V) (a : Bit) :=
    if a = (row t).val v then priv t.1 v else !priv t.1 v
  choose slot hit using (fun t => D.covers (row t) (col t))
  have mark (t : Tag U) : D.label (slot t) = t.1 := by
    apply (unique _ _).mp
    intro v hv
    simpa [col] using D.valid _ _ _ (hit t) v hv
  rw [← count U triple]
  apply Fintype.card_le_of_injective slot
  rintro ⟨a,x⟩ ⟨b,y⟩ same
  have lab : a = b := (mark ⟨a,x⟩).symm.trans
    ((congrArg D.label same).trans (mark ⟨b,y⟩))
  subst b
  have paired := D.cross _ _ _ _ _ (hit ⟨a,x⟩) (same.symm ▸ hit ⟨a,y⟩ :
    D.mem (slot ⟨a,x⟩) (row ⟨a,y⟩) (col ⟨a,y⟩))
  have ok := D.valid _ _ _ paired
  rw [mark] at ok
  have xy : x = y := by
    funext i
    have at_i := ok i.val i.property
    have priv_i := (unique a a).mpr rfl i.val i.property
    have equal : (row ⟨a,y⟩).val i.val = (row ⟨a,x⟩).val i.val := by
      by_contra ne
      simp [col,ne,priv_i] at at_i
    exact (has ⟨a,x⟩ i).symm.trans (equal.symm.trans (has ⟨a,y⟩ i))
  rw [xy]

#print axioms canonical
#print axioms count
#print axioms lower
end
end ProjectionGap.Price
