import Std

/-!
Integer slopes in the chamber control. The geometric hypotheses supplying the
unmarked slope bounds, the leaf projections, strict comparisons and the sign
choices are explained in chambers.md. No real arithmetic is approximated here.
-/
namespace ChamberControl

def bit : Bool → Int
  | false => 0
  | true => 1

/-- At one coordinate, none means unmarked. The penalty uses the sign of
the derivative of D, and d is the derivative before the penalty when unmarked. -/
def digit (k : Int) (x weak positive : Bool) (d : Int) (t : Option Bool) : Int :=
  let b := if positive then 2*k+3 else -(2*k+3)
  match t with
  | none => bit x - d + (if weak then b else 0)
  | some s => bit x - bit s - (if weak then 0 else b)

theorem digit_separates (k : Int) (x weak positive : Bool)
    (d e : Int) (hd : -k ≤ d ∧ d ≤ k) (he : -k ≤ e ∧ e ≤ k)
    (t u : Option Bool)
    (h : digit k x weak positive d t = digit k x weak positive e u ∨
         digit k x weak positive d t = -digit k x weak positive e u) :
    t = u := by
  have hx : 0 ≤ bit x ∧ bit x ≤ 1 := by cases x <;> decide
  rcases t with _ | (_ | _) <;> rcases u with _ | (_ | _) <;> try rfl
  all_goals
    cases weak <;> cases positive <;> simp [digit, bit] at h hx <;> omega

variable {I J : Type}
abbrev Label (I : Type) := I → Option Bool

/-- A projected slope includes the pair coordinates. The separately stored
height coefficient retains the length of the segment when the projection vanishes. -/
structure Jet (J : Type) where
  h : Int
  p : J → Int

def flip (g : Jet J) : Jet J := ⟨-g.h, fun i => -g.p i⟩
def related (u v : Jet J) : Prop :=
  (∀ i, u.p i = v.p i) ∨ (∀ i, u.p i = -v.p i)

def singletonData (k : Int) (ι : I → J) (x weak positive : I → Bool)
    (f : Label I → Jet J) : Prop :=
  ∀ t i, ∃ d : Int, (-k ≤ d ∧ d ≤ k) ∧
    (f t).p (ι i) = digit k (x i) (weak i) (positive i) d (t i)

theorem label_separates {k : Int} {ι : I → J}
    {x weak positive : I → Bool} {f : Label I → Jet J}
    (hf : singletonData k ι x weak positive f)
    {t u : Label I} (h : related (f t) (f u)) : t = u := by
  funext i
  obtain ⟨d, hd, ht⟩ := hf t i
  obtain ⟨e, he, hu⟩ := hf u i
  apply digit_separates k (x i) (weak i) (positive i) d e hd he
  rw [← ht, ← hu]
  exact h.imp (fun a => a (ι i)) (fun a => a (ι i))

/-- The strict local branch of (U+V)⁺ - (U-V)⁺ - V.
a and b record the signs of the two arguments, with true for positive. -/
def combine (a b : Bool) (u v : Jet J) : Jet J :=
  match a, b with
  | true, true => v
  | true, false => u
  | false, true => flip u
  | false, false => flip v

def zeroProj (g : Jet J) : Prop := ∀ i, g.p i = 0
def signed (u v : Jet J) : Prop := u = v ∨ u = flip v

theorem flip_twice (u : Jet J) : flip (flip u) = u := by
  cases u
  simp [flip]

theorem signed_flip {u v : Jet J} (h : signed u v) : signed (flip u) v := by
  rcases h with h | h
  · exact .inr (congrArg flip h)
  · exact .inl ((congrArg flip h).trans (flip_twice v))

theorem remove_signs {u v r s : Jet J}
    (hu : signed u r) (hv : signed v s) (h : related u v) : related r s := by
  rcases hu with rfl | rfl <;> rcases hv with rfl | rfl <;>
    rcases h with h | h <;>
    first
    | apply Or.inl
      intro i
      have hi := h i
      try simp [flip] at hi
      omega
    | apply Or.inr
      intro i
      have hi := h i
      try simp [flip] at hi
      omega

theorem flip_zero (u : Jet J) : zeroProj (flip u) ↔ zeroProj u := by
  simp [zeroProj, flip]

/-- Once both tested forms are strict, a vanishing projection in one child
forces opposite or equal signs in the two tests, respectively. -/
def coherent (a b : Bool) (u v : Jet J) : Prop :=
  (zeroProj u → a ≠ b) ∧ (zeroProj v → a = b)

theorem combine_zero {a b : Bool} {u v : Jet J} (h : coherent a b u v) :
    zeroProj (combine a b u v) ↔ zeroProj u ∨ zeroProj v := by
  cases a <;> cases b <;> simp [combine, flip_zero, coherent] at h ⊢ <;> simp [h]

inductive Tree (I : Type) where
  | leaf (t : Label I)
  | node (a b : Bool) (l r : Tree I)

def occurs (t : Label I) : Tree I → Prop
  | .leaf c => c = t
  | .node _ _ l r => occurs t l ∨ occurs t r

def distinct : Tree I → Prop
  | .leaf _ => True
  | .node _ _ l r =>
    distinct l ∧ distinct r ∧ ∀ c, occurs c l → occurs c r → False

variable (f : Label I → Jet J)

def root : Tree I → Jet J
  | .leaf t => f t
  | .node a b l r => combine a b (root l) (root r)

def clear : Tree I → Prop
  | .leaf _ => True
  | .node _ _ l r => clear l ∧ clear r ∧ ¬related (root f l) (root f r)

/-- Only constrain the signs at nodes with two nonzero comparison projections. -/
def valid : Tree I → Prop
  | .leaf _ => True
  | .node a b l r =>
    valid l ∧ valid r ∧
    (¬related (root f l) (root f r) → coherent a b (root f l) (root f r))

theorem signed_leaf (t : Tree I) : ∃ c, occurs c t ∧ signed (root f t) (f c) := by
  induction t with
  | leaf c => exact ⟨c, rfl, .inl rfl⟩
  | node a b l r ihl ihr =>
    obtain ⟨c, hc, sc⟩ := ihl
    obtain ⟨d, hd, sd⟩ := ihr
    cases a <;> cases b
    · exact ⟨d, .inr hd, signed_flip sd⟩
    · exact ⟨c, .inl hc, signed_flip sc⟩
    · exact ⟨c, .inl hc, sc⟩
    · exact ⟨d, .inr hd, sd⟩

theorem tree_clear {k : Int} {ι : I → J} {x weak positive : I → Bool}
    (hf : singletonData k ι x weak positive f)
    (t : Tree I) (hd : distinct t) : clear f t := by
  induction t with
  | leaf _ => trivial
  | node a b l r ihl ihr =>
    obtain ⟨dl, dr, disj⟩ := hd
    refine ⟨ihl dl, ihr dr, ?_⟩
    obtain ⟨c, hc, sc⟩ := signed_leaf f l
    obtain ⟨d, hd, sd⟩ := signed_leaf f r
    intro h
    have eq := label_separates hf (remove_signs sc sd h)
    exact disj d (eq ▸ hc) hd

theorem tree_zero (t : Tree I) (hc : clear f t) (hv : valid f t) :
    zeroProj (root f t) ↔ ∃ c, occurs c t ∧ zeroProj (f c) := by
  induction t with
  | leaf c => simp [occurs, root]
  | node a b l r ihl ihr =>
    obtain ⟨cl, cr, h⟩ := hc
    obtain ⟨vl, vr, co⟩ := hv
    rw [root, combine_zero (co h), ihl cl vl, ihr cr vr]
    constructor
    · rintro (⟨c, hc, hz⟩ | ⟨c, hc, hz⟩)
      · exact ⟨c, Or.inl hc, hz⟩
      · exact ⟨c, Or.inr hc, hz⟩
    · rintro ⟨c, hc, hz⟩
      rcases hc with hl | hr
      · exact Or.inl ⟨c, hl, hz⟩
      · exact Or.inr ⟨c, hr, hz⟩

/-- The word in the wall equation supplies the marked bits on the weak set.
This label need not occur in the tree. -/
def target (x weak : I → Bool) : Label I :=
  fun i => if weak i then some (x i) else none

/-- The geometric proof gives a zero projection at the matching label.
Off-tree data can be formal, with a zero reference at the omitted label. -/
theorem primitive_root {k : Int} {ι : I → J} {x weak positive : I → Bool}
    (hf : singletonData k ι x weak positive f)
    (hh : ∀ c, (f c).h = 1) (hz : zeroProj (f (target x weak)))
    (t : Tree I) (hd : distinct t) (hv : valid f t) :
    clear f t ∧
    (zeroProj (root f t) ↔ occurs (target x weak) t) ∧
    ((root f t).h = 1 ∨ (root f t).h = -1) := by
  have hc := tree_clear f hf t hd
  refine ⟨hc, ?_, ?_⟩
  · rw [tree_zero f t hc hv]
    constructor
    · rintro ⟨c, h, z⟩
      have eq : c = target x weak :=
        label_separates hf (.inl (fun i => (z i).trans (hz i).symm))
      exact eq ▸ h
    · exact fun h => ⟨_, h, hz⟩
  · obtain ⟨c, _, h | h⟩ := signed_leaf f t
    · exact Or.inl (by rw [h, hh])
    · exact Or.inr (by simp [h, flip, hh])

#print axioms digit_separates
#print axioms label_separates
#print axioms tree_clear
#print axioms tree_zero
#print axioms primitive_root
end ChamberControl
