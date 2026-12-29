import Std

namespace AddressSlices

abbrev Role := Fin 3
variable {W : Type}

-- List argument also used in TwoWitnesses.avoid.
theorem avoid {xs ban : List W} (nd : xs.Nodup) (h : ban.length < xs.length) :
    ∃ x ∈ xs, x ∉ ban := by
  classical
  induction xs generalizing ban with
  | nil => simp at h
  | cons x xs ih =>
    by_cases hx : x ∈ ban
    · obtain ⟨off, tail⟩ := List.nodup_cons.mp nd
      have short : (ban.erase x).length < xs.length := by
        rw [List.length_erase_of_mem hx]
        have pos : 0 < ban.length := List.length_pos_of_mem hx
        rw [List.length_cons] at h
        omega
      obtain ⟨y, hy, miss⟩ := ih tail short
      have ne : y ≠ x := fun e => off (e ▸ hy)
      exact ⟨y, List.mem_cons_of_mem _ hy, fun hit => miss ((List.mem_erase_of_ne ne).mpr hit)⟩
    · exact ⟨x, List.mem_cons_self .., hx⟩


abbrev Proposal (W : Type) := Bool × Role × W

def tried (b : Bool) (l : List (Proposal W)) : List W :=
  (l.filter (fun x => x.1 == b)).map (fun x => x.2.2)

theorem split (l : List (Proposal W)) :
    (tried false l).length + (tried true l).length = l.length := by
  unfold tried
  simp only [List.length_map]
  induction l with
  | nil => rfl
  | cons p ps ih =>
    simp at ih
    cases e : p.1 <;> simp [List.filter_cons,e] <;> omega

theorem missedSlice {n : Nat} (pools : Bool → Role → List W) (l : List (Proposal W))
    (short : l.length < 2*n)
    (nd : ∀ b i, (pools b i).Nodup)
    (wide : ∀ b i, n ≤ (pools b i).length) :
    ∃ (b : Bool) (x : Role → W), ∀ i, x i ∈ pools b i ∧ (b,i,x i) ∉ l := by
  classical
  have add := split l
  obtain ⟨b,few⟩ : ∃ b, (tried b l).length < n := by
    by_cases h : (tried false l).length < n
    · exact ⟨false,h⟩
    · exact ⟨true,by omega⟩
  have pick := fun i => avoid (nd b i) (Nat.lt_of_lt_of_le few (wide b i))
  let x := fun i => Classical.choose (pick i)
  refine ⟨b,x,?_⟩
  intro i
  obtain ⟨mem,off⟩ := Classical.choose_spec (pick i)
  refine ⟨mem, fun hit => off ?_⟩
  apply List.mem_map.mpr
  exact ⟨(b,i,x i),List.mem_filter.mpr ⟨hit,by simp⟩,rfl⟩

abbrev Label (W : Type) := Role → W → Bool

def maj (x : Role → W) (f : Label W) :=
  if f 0 (x 0) = f 1 (x 1) then f 0 (x 0) else f 2 (x 2)

theorem spare (x : Role → W) (f : Label W) (k : Role) :
    ∃ i, i ≠ k ∧ f i (x i) = maj x f := by
  let v := fun j => f j (x j)
  have twice : ∀ i j : Role, i ≠ j → v i = v j → v i = maj x f →
      ∃ z, z ≠ k ∧ f z (x z) = maj x f := by
    intro i j ne eq yes
    by_cases e : i = k
    · subst k; exact ⟨j,Ne.symm ne,eq.symm.trans yes⟩
    · exact ⟨i,e,yes⟩
  by_cases h : v 0 = v 1
  · exact twice 0 1 (by decide) h (if_pos h).symm
  have yes : v 2 = maj x f := (if_neg h).symm
  by_cases e : v 2 = v 0
  · exact twice 2 0 (by decide) e yes
  have e' : v 2 = v 1 := by
    cases a : v 0 <;> cases b : v 1 <;> cases c : v 2 <;> simp_all
  exact twice 2 1 (by decide) e' yes

-- Each pool contains exactly the words compatible with the digits
-- already exposed in that role, without imposing any label constraints.
theorem restore (x : Role → W) (pools : Role → List W) (ban : List (Role × W))
    (ok : ∀ i, x i ∈ pools i)
    (nd : ∀ i, (pools i).Nodup)
    (wide : ∀ i, ban.length < (pools i).length)
    (k : Role) (miss : ∀ i, i ≠ k → (i,x i) ∉ ban) :
    ∃ y : Role → W, (∀ i, y i ∈ pools i ∧ (i,y i) ∉ ban) ∧
      ∀ f : Label W, ∃ i, f i (y i) = maj x f := by
  obtain ⟨w,mem,off⟩ := avoid (ban := ban.map Prod.snd) (nd k)
    (by rw [List.length_map]; exact wide k)
  let y := fun i => if i = k then w else x i
  refine ⟨y,?_,?_⟩
  · intro i
    by_cases e : i = k
    · subst i
      have h : (k,w) ∉ ban := fun hit => off (List.mem_map.mpr ⟨(k,w),hit,rfl⟩)
      simpa [y] using And.intro mem h
    · simpa [y,e] using And.intro (ok i) (miss i e)
  · intro f
    obtain ⟨i,ne,h⟩ := spare x f k
    exact ⟨i,by simpa only [y,if_neg ne] using h⟩

#print axioms missedSlice
#print axioms spare
#print axioms restore

end AddressSlices
