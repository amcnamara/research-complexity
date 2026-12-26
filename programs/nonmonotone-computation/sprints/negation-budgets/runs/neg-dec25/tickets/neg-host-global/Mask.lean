import Std

namespace HostMask

/- On the two tracks, an odd cut with opposite terminal colors
   sees all switches. A degree witness must use the switch from
   the first input track at every step. -/

def tracks (side : Nat → Bool → Bool) (w : Nat → Bool) (k : Nat) : Prop :=
  ∀ i, i < k → ∀ b, side (i+1) (b ^^ w i) = side i b

theorem distinguish {side : Nat → Bool → Bool} {w : Nat → Bool} {k : Nat}
    (valid : tracks side w k) (start : side 0 false ≠ side 0 true)
    (i : Nat) (hi : i ≤ k) : side i false ≠ side i true := by
  induction i with
  | zero => exact start
  | succ i ih =>
    have a := valid i hi false
    have b := valid i hi true
    specialize ih (by omega)
    cases h : w i <;> simp [h] at a b
    · rw [a, b]
      exact ih
    · rw [b, a]
      exact Ne.symm ih

theorem cut_word {side : Nat → Bool → Bool} {w v : Nat → Bool} {k : Nat}
    (hw : tracks side w k) (hv : tracks side v k)
    (start : side 0 false ≠ side 0 true) (i : Nat) (hi : i < k) : w i = v i := by
  have a := hw i hi false
  have b := hv i hi false
  have ne := distinguish hw start (i+1) hi
  cases h : w i <;> cases g : v i <;> simp [h,g] at a b
  · rfl
  · exact (ne (a.trans b.symm)).elim
  · exact (ne (b.trans a.symm)).elim
  · rfl

theorem join_word {used : Nat → Bool → Prop} {w v : Nat → Bool} {k : Nat}
    (required : ∀ i, i < k → used i (w i))
    (available : ∀ i, i < k → ∀ b, used i b → b = v i)
    (i : Nat) (hi : i < k) : w i = v i :=
  available i hi (w i) (required i hi)

variable {α β γ : Type}

private theorem count (xs ys : List α) (nd : xs.Nodup) (sub : xs ⊆ ys) :
    xs.length ≤ ys.length := by
  classical
  induction xs generalizing ys with
  | nil => simp
  | cons x xs ih =>
    have hx : x ∈ ys := sub (by simp)
    obtain ⟨out, tail⟩ := List.nodup_cons.mp nd
    have sub' : xs ⊆ ys.erase x := by
      intro z hz
      have ne : z ≠ x := by
        intro e
        exact out (e ▸ hz)
      exact (List.mem_erase_of_ne ne).mpr (sub (by simp [hz]))
    have step := ih _ tail sub'
    have pos : 0 < ys.length := List.length_pos_of_mem hx
    rw [List.length_erase_of_mem hx] at step
    simp only [List.length_cons]
    omega

/- Each possible functional can witness a non-default answer
   for at most one mask even as the free input varies. -/
theorem common_mask (words : List α) (atoms : List β)
    (hit : β → α → γ → Prop)
    (uniq : ∀ b, b ∈ atoms → ∀ w v x y, hit b w x → hit b v y → w = v)
    (nd : words.Nodup) (budget : atoms.length < words.length) :
    ∃ w, w ∈ words ∧ ∀ b, b ∈ atoms → ∀ x, ¬ hit b w x := by
  classical
  have ne : Nonempty α := by
    cases words with
    | nil => simp at budget
    | cons x _ => exact ⟨x⟩
  let code (b : β) : α :=
    if h : ∃ w, ∃ x, hit b w x then Classical.choose h else Classical.choice ne
  apply Classical.byContradiction
  intro fail
  have sub : words ⊆ atoms.map code := by
    intro w hw
    have ex : ∃ b, b ∈ atoms ∧ ∃ x, hit b w x := by
      apply Classical.byContradiction
      intro no
      exact fail ⟨w, hw, fun b hb x yes => no ⟨b, hb, x, yes⟩⟩
    obtain ⟨b, hb, x, yes⟩ := ex
    refine List.mem_map.mpr ⟨b, hb, ?_⟩
    have h : ∃ v, ∃ y, hit b v y := ⟨w, x, yes⟩
    obtain ⟨y, hy⟩ := Classical.choose_spec h
    simp only [code, dif_pos h]
    exact uniq b hb _ _ _ _ hy yes
  have q := count _ _ nd sub
  rw [List.length_map] at q
  omega

#print axioms cut_word
#print axioms join_word
#print axioms common_mask
end HostMask
