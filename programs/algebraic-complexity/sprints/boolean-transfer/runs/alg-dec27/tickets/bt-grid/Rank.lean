import Std

/-!
Tree network factorization for (5) in threshold.md over F₂.
A hidden label is summed by XOR, factors combine by AND. Repeated
slot data can be used on both sides. The final statement counts the
number of separated products, without a matrix rank library.
-/

namespace GridRank

variable {A B I X Y D : Type}

def parity (l : List A) (f : A → Bool) : Bool :=
  l.foldr (fun a b => f a ^^ b) false

theorem pcongr (l : List A) {f g : A → Bool} (e : ∀ a, f a = g a) :
    parity l f = parity l g := by rw [funext e]

theorem padd (l : List A) (f g : A → Bool) :
    parity l (fun i => f i ^^ g i) = (parity l f ^^ parity l g) := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    change ((f a ^^ g a) ^^ parity l _) = ((f a ^^ parity l f) ^^ (g a ^^ parity l g))
    rw [ih]
    cases f a <;> cases g a <;> cases parity l f <;> cases parity l g <;> rfl

theorem pmul (l : List A) (f : A → Bool) (b : Bool) :
    parity l (fun i => f i && b) = (parity l f && b) := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    change ((f a && b) ^^ parity l _) = ((f a ^^ parity l f) && b)
    rw [ih]
    cases b <;> cases f a <;> cases parity l f <;> rfl

theorem swap (l : List A) (r : List B) (f : A → B → Bool) :
    parity l (fun a => parity r (f a)) =
      parity r (fun b => parity l (fun a => f a b)) := by
  induction l with
  | nil =>
    change false = parity r (fun _ => false)
    induction r with
    | nil => rfl
    | cons b r h =>
      change false = (false ^^ parity r (fun _ => false))
      rw [← h]
      rfl
  | cons a l ih =>
    change (parity r (f a) ^^ parity l _) =
      parity r (fun b => f a b ^^ parity l (fun x => f x b))
    rw [ih, padd]

def pairs (l : List A) (r : List B) := l.flatMap fun a => r.map (fun b => (a,b))

theorem count (l : List A) (r : List B) :
    (pairs l r).length = l.length * r.length := by
  induction l with
  | nil => simp [pairs]
  | cons a l ih =>
    change ((r.map (fun b => (a,b))) ++ pairs l r).length = _
    simp [ih, Nat.succ_mul, Nat.add_comm]

theorem pairSum (l : List A) (r : List B) (f : A × B → Bool) :
    parity (pairs l r) f = parity l (fun i => parity r (fun j => f (i,j))) := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    change parity ((r.map (fun b => (a,b))) ++ pairs l r) f =
      (parity r (fun j => f (a,j)) ^^ parity l _)
    rw [← ih]
    clear ih
    generalize pairs l r = rem
    induction r with
    | nil => simp [parity]
    | cons b r hr =>
      change (f (a,b) ^^ parity (_ ++ rem) f) =
        ((f (a,b) ^^ parity r _) ^^ parity rem f)
      rw [hr, Bool.xor_assoc]

theorem pairMul (l : List A) (r : List B) (f : A → Bool) (g : B → Bool) :
    parity (pairs l r) (fun a => f a.1 && g a.2) =
      (parity l f && parity r g) := by
  rw [pairSum, ← pmul]
  apply pcongr
  intro a
  simp only
  rw [Bool.and_comm (f a) (parity r g), ← pmul]
  exact pcongr _ fun b => Bool.and_comm _ _

theorem select [DecidableEq A] (l : List A) (nd : l.Nodup)
    (x : A) (f : A → Bool) :
    parity l (fun i => decide (i = x) && f i) =
      if x ∈ l then f x else false := by
  induction l with
  | nil => simp [parity]
  | cons a l ih =>
    obtain ⟨ne, nodup⟩ := List.nodup_cons.mp nd
    change ((decide (a = x) && f a) ^^ parity l _) = _
    rw [ih nodup]
    by_cases h : a = x
    · subst a
      simp [ne]
    · simp [h, Ne.symm h]

abbrev Wire (I X Y : Type) := I → X → Y → Bool

def turn (f : Wire I X Y) : Wire I Y X := fun i y x => f i x y

/-- The parent edge index is on the X side of the separated representation. -/
def Rep (f : Wire I X Y) (n : Nat) : Prop :=
  ∃ (J : Type) (l : List J) (a : J → I → X → Bool) (b : J → Y → Bool),
    l.length = n ∧ ∀ i x y, f i x y = parity l (fun j => a j i x && b j y)

theorem leafRep (f : I → X → Bool) :
    Rep (fun i x (_ : Y) => f i x) 1 :=
  ⟨Unit, [()], fun _ => f, fun _ _ => true, rfl, by simp [parity]⟩

theorem cross [DecidableEq I] (ids : List I) (nd : ids.Nodup) (all : ∀ i, i ∈ ids)
    {f : Wire I X Y} {n : Nat} (h : Rep f n) :
    Rep (turn f) (n * ids.length) := by
  obtain ⟨J,l,a,b,sz,eq⟩ := h
  refine ⟨J × I, pairs l ids, fun z i y => decide (z.2 = i) && b z.1 y,
    fun z x => a z.1 z.2 x, by rw [count,sz], ?_⟩
  intro i y x
  rw [turn, eq, pairSum]
  apply pcongr
  intro j
  simp only [Bool.and_assoc]
  rw [select ids nd i (fun t => b j y && a j t x), if_pos (all i), Bool.and_comm]

def join (ids : List I) (op : I → I → I → X → Bool)
    (f g : Wire I X Y) : Wire I X Y :=
  fun i x y => parity (pairs ids ids) fun t =>
    op i t.1 t.2 x && (f t.1 x y && g t.2 x y)

theorem joinRep {f g : Wire I X Y} {n m : Nat} (hf : Rep f n) (hg : Rep g m)
    (ids : List I) (op : I → I → I → X → Bool) :
    Rep (join ids op f g) (n*m) := by
  obtain ⟨J,l,a,b,sl,hl⟩ := hf
  obtain ⟨K,r,c,d,sr,hr⟩ := hg
  refine ⟨J × K, pairs l r, fun z i x => parity (pairs ids ids) fun t =>
    op i t.1 t.2 x && (a z.1 t.1 x && c z.2 t.2 x),
    fun z y => b z.1 y && d z.2 y, by rw [count,sl,sr], ?_⟩
  intro i x y
  unfold join
  simp only [← pmul]
  rw [swap (pairs l r) (pairs ids ids)]
  apply pcongr
  intro t
  rw [hl, hr, ← pairMul, Bool.and_comm, ← pmul]
  apply pcongr
  intro z
  ac_rfl

/-- The two counts give cut edges for a parent on the left or right.
    Each fork can have its own weights, including constants. -/
inductive Network (ids : List I) : Wire I X Y → Nat → Nat → Prop where
  | left (f : I → X → Bool) : Network ids (fun i x _ => f i x) 0 1
  | right (g : I → Y → Bool) : Network ids (fun i _ y => g i y) 1 0
  | inLeft {f g p q u v} (op : I → I → I → X → Bool)
      (a : Network ids f p q) (b : Network ids g u v) :
      Network ids (join ids op f g) (p+u) (p+u+1)
  | inRight {f g p q u v} (op : I → I → I → Y → Bool)
      (a : Network ids f p q) (b : Network ids g u v) :
      Network ids (turn (join ids op (turn f) (turn g))) (q+v+1) (q+v)

theorem networkRep [DecidableEq I] {ids : List I} (nd : ids.Nodup)
    (all : ∀ i, i ∈ ids) {f : Wire I X Y} {p q : Nat} (tree : Network ids f p q) :
    Rep f (ids.length ^ p) ∧ Rep (turn f) (ids.length ^ q) := by
  induction tree with
  | left a =>
    rw [Nat.pow_succ, Nat.pow_zero]
    exact ⟨leafRep a, cross ids nd all (leafRep a)⟩
  | right b =>
    rw [Nat.pow_succ, Nat.pow_zero]
    exact ⟨cross ids nd all (leafRep b), leafRep b⟩
  | inLeft op _ _ h g =>
    rw [Nat.pow_succ, Nat.pow_add]
    have t := joinRep h.1 g.1 ids op
    exact ⟨t, cross ids nd all t⟩
  | inRight op _ _ h g =>
    rw [Nat.pow_succ, Nat.pow_add]
    have t := joinRep h.2 g.2 ids op
    exact ⟨cross ids nd all t, t⟩

/-- With the parent on the outside, make the tag read on the inside a
    function of the outside slots. The cost is one factor per possible tag. -/
theorem slotCut [DecidableEq I] [DecidableEq D] {ids : List I}
    (nd : ids.Nodup) (all : ∀ i, i ∈ ids)
    {f : Wire I (X × D) Y} {p q : Nat} (tree : Network ids f p q)
    (tags : List D) (uniq : tags.Nodup) (tag : Y → D) (covers : ∀ y, tag y ∈ tags)
    (root : I) :
    ∃ (J : Type) (l : List J) (a : J → X → Bool) (b : J → Y → Bool),
      l.length = ids.length ^ q * tags.length ∧
      ∀ x y, f root (x, tag y) y = parity l (fun j => a j x && b j y) := by
  obtain ⟨J,l,a,b,sz,eq⟩ := (networkRep nd all tree).2
  refine ⟨J × D, pairs l tags, fun z x => b z.1 (x,z.2),
    fun z y => decide (z.2 = tag y) && a z.1 root y, by rw [count,sz], ?_⟩
  intro x y
  change turn f root y (x, tag y) = _
  rw [eq, pairSum]
  apply pcongr
  intro j
  have e := select tags uniq (tag y) (fun t => a j root y && b j (x,t))
  rw [if_pos (covers y)] at e
  rw [← e]
  apply pcongr
  intro t
  simp only
  ac_rfl

#print axioms slotCut

end GridRank
