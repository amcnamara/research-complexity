import Std

/-! An arbitrary clique, indexed in any order by the threshold number of
places, must occupy each place once. The selector-to-leaf edges each read
one bit. Slots are edges of the fixed host, with no invalid slot values. -/
namespace Star

private theorem fit {X : Type} (xs ys : List X) (nd : xs.Nodup)
    (sub : ∀ x, x ∈ xs → x ∈ ys) : xs.length ≤ ys.length := by
  classical
  induction xs generalizing ys with
  | nil => exact Nat.zero_le _
  | cons a xs ih =>
    obtain ⟨out,tail⟩ := List.nodup_cons.mp nd
    have ha := sub a (by simp)
    have small := ih (ys.erase a) tail (by
      intro b hb
      have ne : b ≠ a := fun eq => out (eq ▸ hb)
      exact (List.mem_erase_of_ne ne).mpr (sub b (by simp [hb])))
    have pos := List.length_pos_of_mem ha
    rw [List.length_erase_of_mem ha] at small
    rw [List.length_cons]
    omega

private theorem full {X : Type} (xs : List X) (nd : xs.Nodup)
    (all : ∀ x, x ∈ xs) (f : X → X) (inj : ∀ x y, x ≠ y → f x ≠ f y)
    (t : X) : ∃ i, f i = t := by
  classical
  apply Classical.byContradiction
  intro miss
  have absent : t ∉ xs.map f := by
    intro mem
    obtain ⟨i,_,hi⟩ := List.mem_map.mp mem
    exact miss ⟨i,hi⟩
  have fresh : (xs.map f).Nodup := List.pairwise_map.mpr (nd.imp (fun h => inj _ _ h))
  have bad := fit _ xs (List.nodup_cons.mpr ⟨absent,fresh⟩) (fun x _ => all x)
  simp at bad
  omega

inductive Place (R F : Type) where
  | selector
  | row (r : R)
  | filler (t : F)

inductive Vertex (A P R F Z : Type) (W : R → Type) where
  | center (a : A)
  | leaf (p : P) (r : R) (w : W r)
  | fill (t : F)
  | unused (z : Z)

variable {A P R F Z : Type} {W : R → Type}

def place : Vertex A P R F Z W → Place R F
  | .center _ => .selector
  | .leaf _ r _ => .row r
  | .fill t => .filler t
  | .unused _ => .selector

variable (dest : ∀ r, W r → R) (flag : A → P → ∀ r, W r → Bool)

def edge : Vertex A P R F Z W → Vertex A P R F Z W → Prop
  | .unused _, _ | _, .unused _ => False
  | .fill i, .fill j => i ≠ j
  | .fill _, _ | _, .fill _ => True
  | .center _, .center _ => False
  | .center a, .leaf p r w | .leaf p r w, .center a => flag a p r w = true
  | .leaf p r w, .leaf p' r' w' => p = p' ∧ r ≠ r' ∧ dest r w ≠ dest r' w'

theorem symmetric (u v : Vertex A P R F Z W) :
    edge dest flag u v ↔ edge dest flag v u := by
  cases u <;> cases v <;> simp [edge]
  · exact ⟨fun t => ⟨t.1.symm, Ne.symm t.2.1, Ne.symm t.2.2⟩,
            fun t => ⟨t.1.symm, Ne.symm t.2.1, Ne.symm t.2.2⟩⟩
  · exact ne_comm

private theorem colors (u v : Vertex A P R F Z W) :
    edge dest flag u v → place u ≠ place v := by
  cases u <;> cases v <;> simp [place, edge]
  exact fun _ h _ => h

/-- Each row chooses a present slot and no two slots name the same partner. -/
def matching (a : A) (p : P) : Prop :=
  ∃ f : ∀ r, W r, (∀ r, flag a p r (f r) = true) ∧
    ∀ r s, r ≠ s → dest r (f r) ≠ dest s (f s)

/-- The witness assigns vertices in arbitrary order. Its domain has one
element per row, one per filler and a single selector place. -/
def clique (F Z : Type) : Prop :=
  ∃ f : Place R F → Vertex A P R F Z W, ∀ i j, i ≠ j → edge dest flag (f i) (f j)

theorem projection (Z : Type) (r₀ : R) (xs : List (Place R F)) (nd : xs.Nodup)
    (all : ∀ t, t ∈ xs) :
    clique dest flag F Z ↔ ∃ a p, matching dest flag a p := by
  constructor
  · rintro ⟨f,h⟩
    have sat := full xs nd all (fun i => place (f i))
      (fun i j ne => colors dest flag _ _ (h i j ne))
    let idx := fun t => Classical.choose (sat t)
    let g := fun t => f (idx t)
    have hg (t) : place (g t) = t := Classical.choose_spec (sat t)
    have adj (i j) (ne : i ≠ j) : edge dest flag (g i) (g j) := by
      apply h
      intro e
      exact ne ((hg i).symm.trans ((congrArg (fun l => place (f l)) e).trans (hg j)))
    have center : ∃ a, g .selector = .center a := by
      have hs := hg .selector
      have hr := adj .selector (.row r₀) (by simp)
      cases e : g .selector <;> rw [e] at hs hr <;> simp [place, edge] at *
    obtain ⟨a,ha⟩ := center
    have leaves (r : R) : ∃ p w, g (.row r) = .leaf p r w := by
      have hs := hg (.row r)
      cases e : g (.row r) with
      | leaf p r' w =>
        rw [e] at hs
        have same : r' = r := Place.row.inj hs
        subst r'
        exact ⟨p,w,rfl⟩
      | _ => rw [e] at hs; contradiction
    let p := fun r => Classical.choose (leaves r)
    let w := fun r => Classical.choose (Classical.choose_spec (leaves r))
    have hw (r) : g (.row r) = .leaf (p r) r (w r) :=
      Classical.choose_spec (Classical.choose_spec (leaves r))
    have links (r s : R) (ne : r ≠ s) :
        p r = p s ∧ r ≠ s ∧ dest r (w r) ≠ dest s (w s) := by
      have e := adj (.row r) (.row s) (by simp [ne])
      rw [hw, hw] at e
      exact e
    refine ⟨a,p r₀,w,?_,fun r s ne => (links r s ne).2.2⟩
    intro r
    have same : p r = p r₀ := by
      by_cases e : r = r₀
      · exact congrArg p e
      exact (links r r₀ e).1
    have e := adj .selector (.row r) (by simp)
    rw [ha,hw,same] at e
    exact e
  · rintro ⟨a,p,w,enabled,distinct⟩
    let f : Place R F → Vertex A P R F Z W
      | .selector => .center a
      | .row r => .leaf p r (w r)
      | .filler t => .fill t
    refine ⟨f,?_⟩
    intro i j ne
    cases i <;> cases j <;> simp_all [f,edge]

#print axioms symmetric
#print axioms projection
end Star
