import Std

/-! Loss in both restrictions of a single arbitrary shared circuit.
A wire is its Boolean signal. A list in reverse topological order keeps
every earlier gate available for unrestricted reuse. Constants are free.
The unary gate repeats its input as a bookkeeping convention. -/
namespace LateBlock

abbrev Wire (α : Type) := α → Bool
variable {α β : Type}

def K (a : Wire α) : Prop := ∃ i : Bool, a = fun _ => i

def Has (P : Wire α → Prop) (xs : List (Wire α)) (a : Wire α) :=
  K a ∨ P a ∨ a ∈ xs

inductive Op where
  | conj | disj | inv

def gate (o : Op) (a b : Wire α) : Wire α :=
  match o with
  | .conj => fun x => a x && b x
  | .disj => fun x => a x || b x
  | .inv => fun x => !(a x)

inductive Trace (P : Wire α → Prop) : List (Wire α) → Prop where
  | nil : Trace P []
  | add {xs a b o} : Trace P xs → Has P xs a → Has P xs b →
      (o = .inv → a = b) → Trace P (gate o a b :: xs)

def Realizes (P : Wire α → Prop) (f : Wire α) (n : Nat) : Prop :=
  ∃ xs, Trace P xs ∧ Has P xs f ∧ xs.length = n

theorem available {P : Wire α → Prop} {xs a} (h : Has P xs a) (b : Wire α) :
    Has P (b :: xs) a :=
  h.imp_right (Or.imp_right (List.mem_cons_of_mem _))

theorem simplified {P : Wire α → Prop} {xs a b} {o : Op}
    (ha : Has P xs a) (hb : Has P xs b) (unary : o = .inv → a = b)
    (small : K a ∨ K b) : Has P xs (gate o a b) := by
  have c (i : Bool) : Has P xs (fun _ => i) := .inl ⟨i, rfl⟩
  cases o with
  | inv =>
    have ka : K a := small.elim id (by rw [unary rfl]; exact id)
    obtain ⟨i, rfl⟩ := ka
    exact c (!i)
  | conj | disj =>
    rcases small with (⟨i, rfl⟩ | ⟨i, rfl⟩) <;>
      cases i <;> simp [gate] <;> first | assumption | apply c | simpa using ha | simpa using hb

/- The number saved at the next gate on one side. -/
open Classical in
noncomputable def skip (a b : Wire α) : Nat := if K a ∨ K b then 1 else 0

theorem skipK {a b : Wire α} (h : K a ∨ K b) : skip a b = 1 := by
  classical
  simp [skip, h]

theorem extend {P : Wire α → Prop} {xs a b} {o : Op}
    (ok : Trace P xs) (ha : Has P xs a) (hb : Has P xs b) (unary : o = .inv → a = b) :
    ∃ ys, Trace P ys ∧ Has P ys (gate o a b) ∧
      (∀ v, Has P xs v → Has P ys v) ∧ ys.length + skip a b = xs.length + 1 := by
  classical
  by_cases h : K a ∨ K b
  · exact ⟨xs, ok, simplified ha hb unary h, fun _ hv => hv, by rw [skipK h]⟩
  · exact ⟨gate o a b :: xs, .add ok ha hb unary, .inr (.inr (by simp)),
      fun _ hv => available hv _, by simp [skip, h]⟩

/-- Distinct nonconstant slices jointly save at least three gates. Even
    if just one is nonconstant, each restriction saves at least one. -/
def Gap (l r : Nat) (x y : Wire α) :=
  x ≠ y → (K x ∧ K y) ∨
    (1 ≤ l ∧ 1 ≤ r ∧ (¬K x → ¬K y → 3 ≤ l + r))

theorem monotoneGap {l r : Nat} {x y : Wire α} (h : Gap l r x y) (i j : Nat) :
    Gap (l+i) (r+j) x y := by
  intro ne
  rcases h ne with k | ⟨h1,h2,h3⟩
  · exact .inl k
  · exact .inr ⟨by omega, by omega, fun a b => by have := h3 a b; omega⟩

/-- A changing constant input to a gate forces the output constant
    under at least one of the two restrictions. -/
theorem absorbsLeft {a a' : Wire α} (o : Op) (b b' : Wire α)
    (hne : a ≠ a') (ha : K a) (ha' : K a') :
    K (gate o a b) ∨ K (gate o a' b') := by
  obtain ⟨i,rfl⟩ := ha
  obtain ⟨j,rfl⟩ := ha'
  cases i <;> cases j <;> cases o <;>
    simp [gate, K] at hne ⊢ <;> first | left; exact ⟨_, rfl⟩ | right; exact ⟨_, rfl⟩

theorem absorbsRight {b b' : Wire α} (o : Op) (a a' : Wire α)
    (u : o = .inv → a = b) (u' : o = .inv → a' = b')
    (hne : b ≠ b') (hb : K b) (hb' : K b') :
    K (gate o a b) ∨ K (gate o a' b') := by
  obtain ⟨i,rfl⟩ := hb
  obtain ⟨j,rfl⟩ := hb'
  cases o with
  | inv => rw [u rfl, u' rfl]; exact .inl ⟨!i, rfl⟩
  | conj | disj =>
    cases i <;> cases j <;> simp [gate, K] at hne ⊢ <;>
      first | left; exact ⟨_, rfl⟩ | right; exact ⟨_, rfl⟩

theorem propagate {l r i j : Nat} {x y s t : Wire α}
    (ne : x ≠ y) (h : Gap l r x y)
    (left : K x → i = 1) (right : K y → j = 1)
    (absorb : K x → K y → K s ∨ K t) : Gap (l+i) (r+j) s t := by
  intro _
  apply Or.inr
  rcases h ne with ⟨hx,hy⟩ | ⟨h1,h2,h3⟩
  · rw [left hx, right hy]
    exact ⟨by omega, by omega, fun a b => False.elim ((absorb hx hy).elim a b)⟩
  · refine ⟨by omega, by omega, fun _ _ => ?_⟩
    by_cases hx : K x
    · have := left hx; omega
    by_cases hy : K y
    · have := right hy; omega
    have := h3 hx hy
    omega

theorem gateGap {l r : Nat} {a b a' b' : Wire α} {o : Op}
    (ha : Gap l r a a') (hb : Gap l r b b')
    (u : o = .inv → a = b) (u' : o = .inv → a' = b') :
    Gap (l + skip a b) (r + skip a' b') (gate o a b) (gate o a' b') := by
  by_cases na : a ≠ a'
  · exact propagate na ha (fun h => skipK (.inl h)) (fun h => skipK (.inl h))
      (absorbsLeft _ _ _ na)
  by_cases nb : b ≠ b'
  · exact propagate nb hb (fun h => skipK (.inr h)) (fun h => skipK (.inr h))
      (absorbsRight _ _ _ u u' nb)
  exact fun ne => False.elim (ne (by rw [Classical.byContradiction na, Classical.byContradiction nb]))

theorem restrictGate (o : Op) (a b : Wire α) (s : β → α) :
    gate o a b ∘ s = gate o (a ∘ s) (b ∘ s) := by cases o <;> rfl

/-- The primary wires either have the same restriction, or restrict to
    constants on both sides. E.g. set one Boolean coordinate to 0 and 1. -/
structure Slice (P : Wire α → Prop) (Q : Wire β → Prop) (s t : β → α) : Prop where
  raw : ∀ v, P v → Has Q [] (v ∘ s) ∧ Has Q [] (v ∘ t) ∧
    (v ∘ s ≠ v ∘ t → K (v ∘ s) ∧ K (v ∘ t))

variable {P : Wire α → Prop} {Q : Wire β → Prop} {s t : β → α}

theorem project {xs} (sub : Slice P Q s t) (ok : Trace P xs) :
    ∃ ys zs l r, Trace Q ys ∧ Trace Q zs ∧ ys.length + l = xs.length ∧
      zs.length + r = xs.length ∧ ∀ v, Has P xs v →
        Has Q ys (v ∘ s) ∧ Has Q zs (v ∘ t) ∧ Gap l r (v ∘ s) (v ∘ t) := by
  induction ok with
  | nil =>
    refine ⟨[], [], 0, 0, .nil, .nil, rfl, rfl, ?_⟩
    intro v hv
    rcases hv with ⟨i,rfl⟩ | h | h
    · exact ⟨.inl ⟨i,rfl⟩, .inl ⟨i,rfl⟩, fun ne => False.elim (ne rfl)⟩
    · obtain ⟨hl,hr,e⟩ := sub.raw v h
      exact ⟨hl,hr,fun ne => .inl (e ne)⟩
    · simp at h
  | @add xs a b o _ ha hb u ih =>
    obtain ⟨ys,zs,l,r,ty,tz,ly,lz,all⟩ := ih
    obtain ⟨al,ar,ga⟩ := all a ha
    obtain ⟨bl,br,gb⟩ := all b hb
    have us : o = .inv → a ∘ s = b ∘ s := fun ho => by rw [u ho]
    have ut : o = .inv → a ∘ t = b ∘ t := fun ho => by rw [u ho]
    obtain ⟨ys',ty',ol,incL,plen⟩ := extend ty al bl us
    obtain ⟨zs',tz',orr,incR,qlen⟩ := extend tz ar br ut
    refine ⟨ys',zs',l+skip (a ∘ s) (b ∘ s),r+skip (a ∘ t) (b ∘ t),ty',tz',
      by rw [List.length_cons]; omega, by rw [List.length_cons]; omega, ?_⟩
    intro v hv
    by_cases e : v = gate o a b
    · rw [e, restrictGate, restrictGate]
      exact ⟨ol,orr,gateGap ga gb us ut⟩
    · have old : Has P xs v := by simpa [Has, e] using hv
      obtain ⟨vl,vr,g⟩ := all v old
      exact ⟨incL _ vl, incR _ vr, monotoneGap g _ _⟩

/-- A nonconstant first slice alone witnesses the loss of a gate, even
    if the other slice is constant. -/
theorem firstLoss {f n} (sub : Slice P Q s t) (made : Realizes P f n)
    (nc : ¬ K (f ∘ s)) (ne : f ∘ s ≠ f ∘ t) :
    ∃ m, Realizes Q (f ∘ s) m ∧ m + 1 ≤ n := by
  obtain ⟨xs,ok,out,rfl⟩ := made
  obtain ⟨ys,zs,l,r,ty,_,ly,_,all⟩ := project sub ok
  obtain ⟨fl,_,g⟩ := all f out
  rcases g ne with k | ⟨hl,_,_⟩
  · exact False.elim (nc k.1)
  · exact ⟨_,⟨ys,ty,fl,rfl⟩,by omega⟩

/-- Different nonconstant slices of cost at least C force C+2 gates,
    counting the circuit before either restriction only once. -/
theorem twoLoss {f n C} (sub : Slice P Q s t) (made : Realizes P f n)
    (nl : ¬ K (f ∘ s)) (nr : ¬ K (f ∘ t)) (ne : f ∘ s ≠ f ∘ t)
    (cl : ∀ m, Realizes Q (f ∘ s) m → C ≤ m)
    (cr : ∀ m, Realizes Q (f ∘ t) m → C ≤ m) : C + 2 ≤ n := by
  obtain ⟨xs,ok,out,rfl⟩ := made
  obtain ⟨ys,zs,l,r,ty,tz,ly,lz,all⟩ := project sub ok
  obtain ⟨fl,fr,g⟩ := all f out
  have := cl _ ⟨ys,ty,fl,rfl⟩
  have := cr _ ⟨zs,tz,fr,rfl⟩
  rcases g ne with k | ⟨_,_,sum⟩
  · exact False.elim (nl k.1)
  · have := sum nl nr
    omega

#print axioms project
#print axioms firstLoss
#print axioms twoLoss

/- Explicit selectors. The final low block is q exactly when each of
    the h additional primary bits is one. -/
def withBit (b : Bool) (x : α) := (b,x)
def raw (P : Wire α → Prop) (a : Wire (Bool × α)) :=
  a = Prod.fst ∨ ∃ u, P u ∧ a = u ∘ Prod.snd

theorem bitSlice (P : Wire α → Prop) (i j : Bool) :
    Slice (raw P) P (withBit i) (withBit j) := by
  constructor
  rintro _ (rfl | ⟨u,hu,rfl⟩)
  · exact ⟨.inl ⟨i,rfl⟩, .inl ⟨j,rfl⟩, fun _ => ⟨⟨i,rfl⟩,⟨j,rfl⟩⟩⟩
  · exact ⟨.inr (.inl hu), .inr (.inl hu), fun ne => False.elim (ne rfl)⟩

def Dom (α : Type) : Nat → Type
  | 0 => α
  | h+1 => Bool × Dom α h

def inputs (P : Wire α → Prop) : (h : Nat) → Wire (Dom α h) → Prop
  | 0 => P
  | h+1 => raw (inputs P h)

def rep (f : Wire α) : (h : Nat) → Wire (Dom α h)
  | 0 => f
  | h+1 => rep f h ∘ Prod.snd

def blocks (f q : Wire α) : (h : Nat) → Wire (Dom α h)
  | 0 => q
  | h+1 => fun x => if x.1 then blocks f q h x.2 else rep f h x.2

theorem repVar {f : Wire α} (nc : ¬ K f) (h : Nat) : ¬ K (rep f h) := by
  induction h with
  | zero => exact nc
  | succ h ih =>
    rintro ⟨i,eq⟩
    exact ih ⟨i,funext (fun x => congrFun eq (false,x))⟩

theorem different {f q : Wire α} (ne : f ≠ q) (h : Nat) : rep f h ≠ blocks f q h := by
  induction h with
  | zero => exact ne
  | succ h ih =>
    exact fun e => ih (funext (fun x => congrFun e (true,x)))

theorem blocksVar {f : Wire α} (nc : ¬ K f) (q : Wire α) (h : Nat) :
    ¬ K (blocks f q (h+1)) := by
  rintro ⟨i,eq⟩
  exact repVar nc h ⟨i,funext (fun x => congrFun eq (false,x))⟩

theorem strip {f q : Wire α} {h n} (nf : ¬ K f) (ne : f ≠ q)
    (made : Realizes (inputs P (h+2)) (blocks f q (h+2)) n) :
    ∃ m, Realizes (inputs P (h+1)) (blocks f q (h+1)) m ∧ m+1 ≤ n := by
  exact firstLoss (bitSlice (inputs P (h+1)) true false) made
    (blocksVar nf q h) (Ne.symm (different ne (h+1)))

def Lower (P : Wire α → Prop) (f : Wire α) (c : Nat) :=
  ∀ m, Realizes P f m → c ≤ m

theorem changedBlock {f q : Wire α} {h c n} (nf : ¬ K f) (ne : f ≠ q)
    (cf : Lower P f c)
    (made : Realizes (inputs P (h+1)) (blocks f q (h+1)) n) : c + (h+1) ≤ n := by
  induction h generalizing n with
  | zero =>
    obtain ⟨m,r,le⟩ := firstLoss (bitSlice P false true) made nf ne
    have := cf m r
    omega
  | succ h ih =>
    obtain ⟨m,r,le⟩ := strip nf ne made
    have := ih r
    omega

theorem equalBudget {f q : Wire α} {h c n} (nf : ¬ K f) (nq : ¬ K q) (ne : f ≠ q)
    (cf : Lower P f c) (cq : Lower P q c)
    (made : Realizes (inputs P (h+1)) (blocks f q (h+1)) n) : c + (h+1) + 1 ≤ n := by
  induction h generalizing n with
  | zero => exact twoLoss (bitSlice P false true) made nf nq ne cf cq
  | succ h ih =>
    obtain ⟨m,r,le⟩ := strip nf ne made
    have := ih r
    omega

/-- Slice on a low coordinate not present in f. Present that coordinate
    first in the product type. All selector bits remain primary wires. -/
theorem newInput {f a b : Wire α} {h c n}
    {z : Wire (Bool × Dom α (h+1))} (nf : ¬ K f) (cf : Lower P f c)
    (neq : a ≠ b)
    (left : z ∘ withBit false = blocks f a (h+1))
    (right : z ∘ withBit true = blocks f b (h+1))
    (made : Realizes (raw (inputs P (h+1))) z n) : c + (h+1) + 1 ≤ n := by
  have dis : z ∘ withBit false ≠ z ∘ withBit true := by
    rw [left, right]
    suffices ∀ j, blocks f a j ≠ blocks f b j from this (h+1)
    intro j
    induction j with
    | zero => exact neq
    | succ j ih => exact fun e => ih (funext (fun x => congrFun e (true,x)))
  by_cases e : f = a
  · have fb : f ≠ b := e.symm ▸ neq
    have nc : ¬ K (z ∘ withBit true) := by rw [right]; exact blocksVar nf b h
    obtain ⟨m,r,l⟩ := firstLoss (bitSlice _ true false) made nc (Ne.symm dis)
    rw [right] at r
    have := changedBlock nf fb cf r
    omega
  · have nc : ¬ K (z ∘ withBit false) := by rw [left]; exact blocksVar nf a h
    obtain ⟨m,r,l⟩ := firstLoss (bitSlice _ false true) made nc dis
    rw [left] at r
    have := changedBlock nf e cf r
    omega

#print axioms changedBlock
#print axioms equalBudget
#print axioms newInput
end LateBlock
