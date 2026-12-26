import Transfer

/-! An elementary elimination of affine observations. Folding one tag
onto the shared tag doubles the exceptional set and costs at most one site. -/

namespace Extra
open Residual Pointers Finset
open scoped Classical
variable {t : ℕ}

def flipTag (w z x : Tag t) : Tag t :=
  fun j k => (w j k ^^ z j k) ^^ x j k

theorem flip_twice (w z x : Tag t) : flipTag w z (flipTag w z x) = x := by
  funext j k
  unfold flipTag
  cases w j k <;> cases z j k <;> cases x j k <;> rfl

theorem twice : ∀ a : Q, a+a = 0 := by decide

theorem affine (y : Input t) (w z x : Tag t) (i : Fin t) :
    readAt y (flipTag w z x) i = readAt y w i + readAt y z i + readAt y x i := by
  have bit (j : Fin t) (k : Fin 3) :
      (if i ≠ j ∧ flipTag w z x j k then y.2 i j k else 0) =
      (if i ≠ j ∧ w j k then y.2 i j k else 0) +
      (if i ≠ j ∧ z j k then y.2 i j k else 0) +
      (if i ≠ j ∧ x j k then y.2 i j k else 0) := by
    unfold flipTag
    by_cases e : i = j
    · simp [e]
    cases w j k <;> cases z j k <;> cases x j k <;> simp [e,twice]
  simp only [readAt,bit,sum_add_distrib]
  rw [add_add_add_comm (y.1 i) _ (y.1 i),twice,zero_add,add_add_add_comm _ _ (y.1 i)]
  simp only [add_comm,add_left_comm,add_assoc]

def foldTag (w z : Tag t) (j : Fin t) (k : Fin 3) (x : Tag t) :=
  if x j k = w j k then x else flipTag w z x

theorem fold_z {w z : Tag t} {j : Fin t} {k : Fin 3} (diff : z j k ≠ w j k) :
    foldTag w z j k z = w := by
  rw [foldTag,if_neg diff]
  funext m l
  unfold flipTag
  cases w m l <;> cases z m l <;> rfl

theorem lift_row {w : Tag t} (z : Tag t) {i j : Fin t} (ij : i ≠ j) (k : Fin 3)
    {y : Input t} (hy : SingleRow i y) (hw : readAt y w = 0) :
    ∃ y', SingleRow i y' ∧ ∀ x, readAt y' x = readAt y (foldTag w z j k x) := by
  let a := change i j k w (readAt y z i)
  have ha : SingleRow i a := sparse _ _ _ _ _
  refine ⟨y + a,?_,?_⟩
  · intro l hl
    simp [(hy l hl).1,(hy l hl).2,(ha l hl).1,(ha l hl).2]
  intro x
  funext l
  by_cases e : l = i
  · subst l
    rw [read_add]
    by_cases h : x j k = w j k
    · simp [a,change_read i j ij,foldTag,h]
    · simp [a,change_read i j ij,foldTag,h,affine,hw,add_comm]
  rw [other _ _ a ha e]
  simp [readAt,(hy l e).1,(hy l e).2]

/-- On each row outside a small exceptional set of sites, one can
prescribe any increment at u while preserving all observations. -/
def FreeAt (w : Tag t) (Z : List (Tag t)) (u : Tag t) :=
  ∃ T : Group t, T.card ≤ Z.length + 1 ∧ ∀ i ∉ T, ∀ b : Q, ∃ y,
    SingleRow i y ∧ readAt y u i = b ∧ readAt y w = 0 ∧ ∀ z ∈ Z, readAt y z = 0

theorem exceptions (w : Tag t) (Z : List (Tag t)) :
    ∃ C : Finset (Tag t), w ∈ C ∧ C.card ≤ 2^Z.length ∧ ∀ u ∉ C, FreeAt w Z u := by
  generalize e : Z.length = n
  induction n generalizing Z with
  | zero =>
    have : Z = [] := List.length_eq_zero_iff.mp e
    subst Z
    refine ⟨{w},by simp,by simp,?_⟩
    intro u hu
    obtain ⟨j,hj⟩ := Function.ne_iff.mp (show u ≠ w by simpa using hu)
    obtain ⟨k,hk⟩ := Function.ne_iff.mp hj
    refine ⟨{j},by simp,?_⟩
    intro i hi b
    have ij : i ≠ j := by simpa using hi
    refine ⟨change i j k w b,sparse _ _ _ _ _,?_,?_,by simp⟩
    · simp [change_read i j ij,hk]
    · funext l; simp [change_read i j ij]
  | succ n ih =>
    cases Z with
    | nil => simp at e
    | cons z Z =>
      simp only [List.length_cons,Nat.succ.injEq] at e
      subst n
      by_cases h : z = w
      · subst z
        obtain ⟨C,hw,sz,free⟩ := ih Z rfl
        refine ⟨C,hw,by rw [pow_succ]; omega,?_⟩
        intro u hu
        obtain ⟨T,ht,h⟩ := free u hu
        refine ⟨T,by rw [List.length_cons]; omega,?_⟩
        intro i hi b
        obtain ⟨y,hy,e,a,c⟩ := h i hi b
        exact ⟨y,hy,e,a,by simpa only [List.forall_mem_cons] using And.intro a c⟩
      obtain ⟨j,hj⟩ := Function.ne_iff.mp h
      obtain ⟨k,hk⟩ := Function.ne_iff.mp hj
      let P := foldTag w z j k
      obtain ⟨C,hw,sz,free⟩ := ih (Z.map P) (List.length_map P)
      refine ⟨C ∪ C.image (flipTag w z),mem_union_left _ hw,?_,?_⟩
      · rw [pow_succ]
        exact (card_union_le _ _).trans (by have hle := card_image_le (s := C) (f := flipTag w z); omega)
      intro u hu
      have out : P u ∉ C := by
        unfold P foldTag
        split
        · exact fun e => hu (mem_union_left _ e)
        · exact fun e => hu (mem_union_right _ (mem_image.mpr ⟨_,e,flip_twice w z u⟩))
      obtain ⟨T,ht,make⟩ := free _ out
      rw [List.length_map] at ht
      refine ⟨insert j T,?_,?_⟩
      · rw [List.length_cons]
        exact (card_insert_le _ _).trans (Nat.succ_le_succ ht)
      intro i hi b
      simp only [mem_insert,not_or] at hi
      obtain ⟨y,hy,e,a,c⟩ := make i hi.2 b
      obtain ⟨y',hy',lift⟩ := lift_row z hi.1 k hy a
      refine ⟨y',hy',(congrFun (lift u) i).trans e,by simp [lift,foldTag,a],?_⟩
      intro v hv
      rw [lift]
      rcases List.mem_cons.mp hv with rfl | hmem
      · rw [fold_z hk,a]
      exact c _ (List.mem_map_of_mem (f := P) hmem)

def Sees (w : Tag t) (Z : List (Tag t)) (S : Group t) (g : Input t → ℤ) :=
  ∀ x y, readAt x w = readAt y w → (∀ z ∈ Z, readAt x z = readAt y z) →
    (∀ i ∈ S, x.2 i = y.2 i) → g x = g y

theorem translate {s : ℕ} {w : Tag t} {Z : List (Tag t)} {S : Group t}
    {g : Input t → ℤ} (seen : Sees w Z S g) (budget : S.card + Z.length + 1 ≤ s) :
    ∃ C : Finset (Tag t), w ∈ C ∧ C.card ≤ 2^Z.length ∧ Shifts s w C g := by
  obtain ⟨C,hw,size,free⟩ := exceptions w Z
  refine ⟨C,hw,size,?_⟩
  intro A big u out
  obtain ⟨T,ht,make⟩ := free u out
  have ex : ∃ i ∈ A, i ∉ S ∪ T := by
    by_contra no
    have bound : A.card ≤ (S ∪ T).card :=
      card_le_card fun i hi => Classical.byContradiction fun e => no ⟨i,hi,e⟩
    have union := card_union_le S T
    omega
  obtain ⟨i,hi,n⟩ := ex
  simp only [mem_union,not_or] at n
  refine ⟨i,hi,?_⟩
  intro b
  obtain ⟨y,hy,e,a,c⟩ := make i n.2 b
  refine ⟨y,hy,e,a,?_⟩
  intro x
  apply seen
  · funext l; simp [read_add,a]
  · intro z hz
    funext l; simp [read_add,c z hz]
  · intro l hl
    have ne : l ≠ i := fun h => n.1 (h ▸ hl)
    simp [(hy l ne).2]

#print axioms Extra.exceptions
#print axioms Extra.translate
end Extra
