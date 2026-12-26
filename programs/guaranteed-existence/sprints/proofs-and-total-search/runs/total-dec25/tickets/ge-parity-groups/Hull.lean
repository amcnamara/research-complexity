import AffineRows

/-! The affine span is computed by doubling. Each new tag contributes
at most as many new candidates as the old span contained. -/

namespace GroupsBound
open Residual Pointers Extra Finset
open scoped Classical
variable {t : ℕ}

def hull (w : Tag t) : List (Tag t) → Finset (Tag t)
  | [] => {w}
  | z::Z => hull w Z ∪ (hull w Z).image (flipTag w z)

def Same (w : Tag t) (Z : List (Tag t)) (x y : Input t) :=
  readAt x w = readAt y w ∧ ∀ z ∈ Z, readAt x z = readAt y z

variable {w z u : Tag t} {Z : List (Tag t)} {x y : Input t}

theorem Same.tail (h : Same w (z::Z) x y) : Same w Z x y :=
  ⟨h.1,fun a ha => h.2 a (List.mem_cons_of_mem _ ha)⟩

theorem Same.head (h : Same w (z::Z) x y) : readAt x z = readAt y z := h.2 _ (by simp)

theorem Same.trans {p : Input t} (h : Same w Z x y) (e : Same w Z y p) : Same w Z x p :=
  ⟨h.1.trans e.1, fun a ha => (h.2 a ha).trans (e.2 a ha)⟩

theorem Same.hull_eq (h : Same w Z x y) (hu : u ∈ hull w Z) :
    readAt x u = readAt y u := by
  induction Z generalizing u with
  | nil =>
    have e : u = w := by simpa [hull] using hu
    rw [e,h.1]
  | cons a L ih =>
    rw [hull] at hu
    rcases mem_union.mp hu with old | new
    · exact ih h.tail old
    obtain ⟨v,hv,rfl⟩ := mem_image.mp new
    funext i
    rw [affine,affine,h.1,h.head,ih h.tail hv]

theorem card_hull (w : Tag t) (Z : List (Tag t)) : (hull w Z).card ≤ 2^Z.length := by
  induction Z with
  | nil => simp [hull]
  | cons z Z ih =>
    rw [hull,List.length_cons,pow_succ]
    have h := card_image_le (s := hull w Z) (f := flipTag w z)
    exact (card_union_le _ _).trans (by omega)

theorem fold_flip (w z a b : Tag t) (j : Fin t) (k : Fin 3) :
    foldTag w z j k (flipTag w a b) =
      flipTag w (foldTag w z j k a) (foldTag w z j k b) := by
  have casesBit (r s v : Bool) :
      (((r ^^ s) ^^ v) = r) ↔ (s = r ↔ v = r) := by
    cases r <;> cases s <;> cases v <;> decide
  unfold foldTag
  have test : flipTag w a b j k = w j k ↔ (a j k = w j k ↔ b j k = w j k) :=
    casesBit _ _ _
  funext i l
  by_cases e : a j k = w j k <;> by_cases f : b j k = w j k <;>
    simp only [test,e,f,iff_true,true_iff,iff_false,false_iff,not_true_eq_false,not_false_eq_true,
      if_true,if_false] <;>
    unfold flipTag <;> cases w i l <;> cases z i l <;> cases a i l <;> cases b i l <;> rfl

theorem mapped (w z : Tag t) (j : Fin t) (k : Fin 3) (Z : List (Tag t)) :
    hull w (Z.map (foldTag w z j k)) ⊆ (hull w Z).image (foldTag w z j k) := by
  induction Z with
  | nil => simp [hull,foldTag]
  | cons a Z ih =>
    simp only [List.map_cons,hull]
    intro u hu
    rcases mem_union.mp hu with old | new
    · obtain ⟨b,hb,rfl⟩ := mem_image.mp (ih old)
      exact mem_image_of_mem _ (mem_union_left _ hb)
    obtain ⟨b,hb,rfl⟩ := mem_image.mp new
    obtain ⟨c,hc,rfl⟩ := mem_image.mp (ih hb)
    exact mem_image.mpr ⟨flipTag w a c,mem_union_right _ (mem_image_of_mem _ hc),fold_flip ..⟩

theorem outside_fold {j : Fin t} {k : Fin 3} (out : u ∉ hull w (z::Z)) :
    foldTag w z j k u ∉ hull w (Z.map (foldTag w z j k)) := by
  intro h
  obtain ⟨a,ha,e⟩ := mem_image.mp (mapped w z j k Z h)
  have alt : a = u ∨ flipTag w z a = u := by
    unfold foldTag at e
    split at e <;> split at e
    · exact Or.inl e
    · exact Or.inr (by rw [e,flip_twice])
    · exact Or.inr e
    · have same := congrArg (flipTag w z) e
      rw [flip_twice,flip_twice] at same
      exact Or.inl same
  apply out
  rw [hull]
  rcases alt with rfl | rfl
  · exact mem_union_left _ ha
  exact mem_union_right _ (mem_image_of_mem _ ha)

/-- Strengthen Extra.exceptions by identifying the exceptional set
as the very same hull on which all residuals are fixed. -/
theorem outside_free (out : u ∉ hull w Z) : FreeAt w Z u := by
  generalize e : Z.length = n
  induction n generalizing Z u with
  | zero =>
    obtain rfl := List.length_eq_zero_iff.mp e
    obtain ⟨j,hj⟩ := Function.ne_iff.mp (show u ≠ w by simpa [hull] using out)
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
        have ne : u ∉ hull w Z := fun he => out (by rw [hull]; exact mem_union_left _ he)
        obtain ⟨T,ht,make⟩ := ih ne rfl
        refine ⟨T,by rw [List.length_cons]; omega,?_⟩
        intro i hi b
        obtain ⟨y,hy,hb,hw,hZ⟩ := make i hi b
        exact ⟨y,hy,hb,hw,by simpa only [List.forall_mem_cons] using And.intro hw hZ⟩
      obtain ⟨j,hj⟩ := Function.ne_iff.mp h
      obtain ⟨k,hk⟩ := Function.ne_iff.mp hj
      let P := foldTag w z j k
      obtain ⟨T,ht,make⟩ := ih (outside_fold (j := j) (k := k) out) (List.length_map P)
      rw [List.length_map] at ht
      refine ⟨insert j T,?_,?_⟩
      · rw [List.length_cons]
        exact (card_insert_le _ _).trans (Nat.succ_le_succ ht)
      intro i hi b
      simp only [mem_insert,not_or] at hi
      obtain ⟨y,hy,hb,hw,hZ⟩ := make i hi.2 b
      obtain ⟨y',hy',lift⟩ := lift_row z hi.1 k hy hw
      refine ⟨y',hy',(congrFun (lift u) i).trans hb,by simp [lift,foldTag,hw],?_⟩
      intro v hv
      rw [lift]
      rcases List.mem_cons.mp hv with rfl | hmem
      · rw [fold_z hk,hw]
      exact hZ _ (List.mem_map_of_mem (f := P) hmem)

#print axioms GroupsBound.outside_free
end GroupsBound
