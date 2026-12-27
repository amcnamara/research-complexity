import Std

-- The test overwrites both positions from outputs read at the original word.
open scoped Classical
namespace PairTest

abbrev Word (I : Type) := I → Prop
variable {I : Type}
def sub (x y : Word I) := ∀ r, x r → y r
def inc (p : Word I → Prop) := ∀ ⦃x y⦄, sub x y → p x → p y
def put (x : Word I) (i : I) : Word I := fun r => x r ∨ r = i
def drop (x : Word I) (i : I) : Word I := fun r => x r ∧ r ≠ i

def edit (x t : Word I) (i j : I) : Word I :=
  fun r => if r = i ∨ r = j then ¬ t r else x r

def pivot (a d : Word I → Prop) (x : Word I) := ¬a x ∧ d x
def strategy (a d : Word I → Prop) (c x : Word I) : Word I :=
  fun i => a (put x i) ∨ (d (drop x i) ∧ c i)

variable {a d g f : Word I → Prop} {x : Word I} {i j : I}

theorem positive (ha : inc a) (hd : inc d) (c : Word I) (i : I) :
    inc (fun x => strategy a d c x i) := by
  intro x y xy hit
  rcases hit with low | ⟨high,chosen⟩
  · exact .inl (ha (fun r h => h.imp (xy r) id) low)
  · exact .inr ⟨hd (fun r h => ⟨xy r h.1,h.2⟩) high,chosen⟩

theorem broadcast (hg : inc g) (agree : f x ↔ ¬g x) :
    g (edit x (fun _ => f x) i j) ↔ g x := by
  classical
  by_cases value : g x
  · refine iff_of_true (hg ?_ value) value
    intro r hr
    unfold edit
    split
    · exact fun win => agree.mp win value
    · exact hr
  · refine iff_of_false (fun bad => value (hg ?_ bad)) value
    intro r hr
    unfold edit at hr
    split at hr
    · exact False.elim (hr (agree.mpr value))
    · exact hr

theorem exchange (x t : Word I) (i j : I) : edit x t i j = edit x t j i := by
  classical
  funext r
  simp only [edit, or_comm]

-- If guard zero rises, both originals and both colors must be zero.
theorem up (hg : inc g) (hf : inc f) (hd : inc d)
    (cof : ∀ z, g z → f z → a z) (win : f x) (off : ¬g x) (on : d x)
    (c : Word I) (bad : g (edit x (strategy a d c x) i j)) :
    ¬x i ∧ ¬c i := by
  classical
  have need : ¬(¬strategy a d c x i → x i) := by
    intro safe
    have first : sub (edit x (strategy a d c x) i j) (put x j) := by
      intro r hr
      unfold edit at hr
      split at hr
      · rename_i member
        rcases member with rfl | rfl
        · exact .inl (safe hr)
        · exact .inr rfl
      · exact .inl hr
    have high := hg first bad
    have hit : strategy a d c x j :=
      .inl (cof _ high (hf (fun _ h => .inl h) win))
    refine off (hg ?_ bad)
    intro r hr
    unfold edit at hr
    split at hr
    · rename_i member
      rcases member with rfl | rfl
      · exact safe hr
      · exact False.elim (hr hit)
    · exact hr
  have zero : ¬x i := fun h => need (fun _ => h)
  have same : d (drop x i) :=
    hd (fun _ h => ⟨h,fun e => zero (e ▸ h)⟩) on
  exact ⟨zero,fun ch => need (fun miss => False.elim (miss (.inr ⟨same,ch⟩)))⟩

-- If guard one falls, both originals and both colors must be one.
theorem down (hg : inc g) (hf : inc f) (ha : inc a)
    (cof : ∀ z, ¬g z → d z → f z) (lose : ¬f x) (on : g x) (off : ¬a x)
    (c : Word I) (bad : ¬g (edit x (strategy a d c x) i j)) :
    x i ∧ c i := by
  classical
  have need : ¬(x i → ¬strategy a d c x i) := by
    intro safe
    have first : sub (drop x j) (edit x (strategy a d c x) i j) := by
      intro r hr
      unfold edit
      split
      · rename_i member
        have e := member.resolve_right hr.2
        subst r
        exact safe hr.1
      · exact hr.1
    have low : ¬g (drop x j) := fun h => bad (hg first h)
    have miss : x j → ¬strategy a d c x j := by
      intro xj hit
      rcases hit with left | ⟨right,_⟩
      · exact off (ha (fun r h => h.elim id (fun e => e.symm ▸ xj)) left)
      · exact lose (hf (fun _ h => h.1) (cof _ low right))
    refine bad (hg ?_ on)
    intro r hr
    unfold edit
    split
    · rename_i member
      rcases member with rfl | rfl
      · exact safe hr
      · exact miss hr
    · exact hr
  have one : x i := Classical.byContradiction (fun h => need (fun e => False.elim (h e)))
  refine ⟨one, Classical.byContradiction (fun unchosen => need ?_)⟩
  intro _ hit
  rcases hit with left | ⟨_,right⟩
  · exact off (ha (fun _ h => h.elim id (fun e => e.symm ▸ one)) left)
  · exact unchosen right

#print axioms positive
#print axioms broadcast
#print axioms exchange
#print axioms up
#print axioms down

end PairTest
