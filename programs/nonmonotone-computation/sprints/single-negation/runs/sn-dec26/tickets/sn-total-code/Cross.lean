import Std

/- Short supports measured on a list of labels. Take the enumeration
   without repeats for cardinality. -/
namespace TotalCode

abbrev Word (I : Type) := I → Prop
abbrev Gate (I : Type) := Word I → Prop
variable {I : Type}

def sub (x y : Word I) := ∀ i, x i → y i
def mon (u : Gate I) := ∀ ⦃x y⦄, sub x y → u x → u y
def bar (x : Word I) : Word I := fun i => ¬ x i
def del (x : Word I) (i : I) : Word I := fun j => x j ∧ j ≠ i

open Classical in
noncomputable def size (l : List I) (x : Word I) :=
  (l.filter (fun i => decide (x i))).length

theorem subSize (l : List I) {x y : Word I} (h : sub x y) :
    size l x ≤ size l y := by
  classical
  induction l with
  | nil => simp [size]
  | cons i l ih =>
    have p := h i
    simp only [size, List.filter_cons] at ih ⊢
    by_cases a : x i <;> by_cases b : y i <;> simp_all <;> omega

theorem complement (l : List I) (x : Word I) :
    size l x + size l (bar x) = l.length := by
  classical
  induction l with
  | nil => simp [size]
  | cons i l ih =>
    simp only [size, List.filter_cons, bar] at ih ⊢
    by_cases h : x i <;> simp [h] at ih ⊢ <;> omega

theorem strict (l : List I) (x : Word I) (i : I) (atI : i ∈ l) (onI : x i) :
    size l (del x i) < size l x := by
  classical
  induction l with
  | nil => simp at atI
  | cons j l ih =>
    have smaller : size l (del x i) ≤ size l x := subSize l (fun _ h => h.1)
    by_cases e : j = i
    · subst j
      simp only [size, List.filter_cons,del] at smaller ⊢
      simp [onI] at smaller ⊢
      omega
    · have k := ih ((List.mem_cons.mp atI).resolve_left (Ne.symm e))
      simp only [size, List.filter_cons,del] at k ⊢
      by_cases h : x j <;> simp [e,h] at k ⊢ <;> omega

variable (l : List I) (u : Gate I) (a : Nat)

def short (x : Word I) := ∃ s, sub s x ∧ size l s ≤ a ∧ u s

noncomputable def prune : Nat → Gate I
  | 0 => u
  | d+1 => fun x => u x ∧ l.length ≤ a + size l (fun i => prune d (del x i))

theorem positive (hu : mon u) (d : Nat) : mon (prune l u a d) := by
  induction d with
  | zero => exact hu
  | succ d ih =>
    intro x y h hit
    simp only [prune] at hit ⊢
    exact ⟨hu h hit.1, Nat.le_trans hit.2 (Nat.add_le_add_left
      (subSize l (fun _ z => ih (fun j p => ⟨h j p.1,p.2⟩) z)) _)⟩

theorem persists (hu : mon u) (d : Nat) (x : Word I) (yes : short l u a x) :
    prune l u a d x := by
  induction d generalizing x with
  | zero =>
    obtain ⟨s,below,_,hit⟩ := yes
    exact hu below hit
  | succ d ih =>
    obtain ⟨s,below,small,hit⟩ := yes
    refine ⟨hu below hit,?_⟩
    have h : sub (bar s) (fun i => prune l u a d (del x i)) := by
      intro i missing
      exact ih _ ⟨s,fun j p => ⟨below j p,fun e => missing (e ▸ p)⟩,small,hit⟩
    have := subSize l h
    have := complement l s
    omega

theorem recovers (d : Nat) (x : Word I) (limit : size l x ≤ a+d)
    (yes : prune l u a d x) : short l u a x := by
  classical
  induction d generalizing x with
  | zero => exact ⟨x,fun _ p => p,limit,yes⟩
  | succ d ih =>
    rw [prune] at yes
    by_cases tiny : size l x ≤ a
    · exact ⟨x,fun _ p => p,tiny,yes.1⟩
    let v : Word I := fun i => prune l u a d (del x i)
    have many : l.length ≤ a + size l v := yes.2
    have found : ∃ i, i ∈ l ∧ x i ∧ v i := by
      apply Classical.byContradiction
      intro h
      have avoid : sub (fun i => i ∈ l ∧ v i) (bar x) :=
        fun i p q => h ⟨i,p.1,q,p.2⟩
      have same : size l (fun i => i ∈ l ∧ v i) = size l v := by
        unfold size
        congr 1
        apply List.filter_congr
        intro i il
        simp [il]
      have fewer := subSize l avoid
      have := complement l x
      omega
    obtain ⟨i,il,on,hit⟩ := found
    have drop := strict l x i il on
    obtain ⟨s,below,small,p⟩ := ih (del x i) (by omega) hit
    exact ⟨s,fun j e => (below j e).1,small,p⟩

variable (v : Gate I) (b : Nat)

def intersecting :=
  ∀ s t, size l s ≤ a → size l t ≤ b → u s → v t → ∃ i, s i ∧ t i

theorem conflict (cross : intersecting l u a v b) {x y : Word I} (rel : sub x y)
    (low : short l u a x) (high : short l v b (bar y)) : False := by
  obtain ⟨s,sx,ns,yes⟩ := low
  obtain ⟨t,ty,nt,no⟩ := high
  obtain ⟨i,si,ti⟩ := cross s t ns nt yes no
  exact ty i ti (rel i (sx i si))

noncomputable def switched (h k : Nat) : Gate I :=
  fun x => (¬prune l v b k (bar x)) ∨ (prune l u a h x ∧ size l x ≤ a+h)

theorem increasing (hu : mon u) (hv : mon v) (h k : Nat)
    (gap : l.length = a+b+1+(h+k)) (cross : intersecting l u a v b) :
    mon (switched l u a v b h k) := by
  intro x y rel hit
  have reverse : sub (bar y) (bar x) := fun i no on => no (rel i on)
  rcases hit with fine | ⟨small,low⟩
  · exact Or.inl (fun bad => fine (positive l v b hv k reverse bad))
  by_cases less : size l y ≤ a+h
  · exact Or.inr ⟨positive l u a hu h rel small,less⟩
  have tailSize := complement l y
  exact Or.inl (fun bad => conflict l u a v b cross rel
    (recovers l u a h x low small) (recovers l v b k (bar y) (by omega) bad))

theorem exactAnswer (hu : mon u) (hv : mon v) (h k : Nat)
    (gap : l.length = a+b+1+(h+k)) (cross : intersecting l u a v b)
    (x : Word I) (f : Prop) (yes : f → short l u a x)
    (no : ¬f → short l v b (bar x)) : switched l u a v b h k x ↔ f := by
  have refl : sub x x := fun _ p => p
  constructor
  · intro hit
    apply Classical.byContradiction
    intro neg
    rcases hit with off | ⟨p,s⟩
    · exact off (persists l v b hv k _ (no neg))
    exact conflict l u a v b cross refl (recovers l u a h x s p) (no neg)
  intro hit
  by_cases low : size l x ≤ a+h
  · exact Or.inr ⟨persists l u a hu h x (yes hit), low⟩
  have tailSize := complement l x
  exact Or.inl (fun bad => conflict l u a v b cross refl (yes hit)
    (recovers l v b k (bar x) (by omega) bad))

/- The forward construction uses two extra labels. The old lower
   branch is u, the old upper branch v. -/
structure Extra (I : Type) where
  raw : Word I
  p : Prop
  q : Prop

open Classical in
noncomputable def count (x : Extra I) :=
  size l x.raw + (if x.p then 1 else 0) + (if x.q then 1 else 0)

def left (x : Extra I) := x.q ∧ (x.p ∨ v x.raw)
def right (x : Extra I) := x.p ∧ (x.q ∨ ¬u (bar x.raw))
def answer (x : Word I) := u x ∨ (v x ∧ size l x < a)

theorem emptySize : size l (fun _ => False) = 0 := by
  induction l with
  | nil => simp [size]
  | cons i l ih =>
    simp [size] at ih ⊢

theorem taggedTrue (t : 2 ≤ a) (ordered : ∀ z, u z → v z)
    (x : Word I) (yes : answer l u a v x) :
    ∃ s : Extra I, sub s.raw x ∧ (s.p → u x) ∧ (s.q → v x) ∧
      count l s ≤ a ∧ left v s := by
  classical
  rcases yes with hit | ⟨hit,k⟩
  · refine ⟨⟨fun _ => False,True,True⟩,fun _ p => False.elim p,
      fun _ => hit,fun _ => ordered x hit,?_,trivial,.inl trivial⟩
    simpa [count,emptySize] using t
  refine ⟨⟨x,False,True⟩,fun _ h => h,fun h => h.elim,fun _ => hit,?_,trivial,.inr hit⟩
  simp [count]
  omega

theorem taggedFalse (large : a+1 ≤ l.length) (x : Word I)
    (no : ¬answer l u a v x) :
    ∃ s : Extra I, sub s.raw (bar x) ∧ (s.p → ¬u x) ∧ (s.q → ¬v x) ∧
      count l s ≤ l.length-a+1 ∧ right u s := by
  classical
  have fail : ¬u x := fun t => no (Or.inl t)
  by_cases hit : v x
  · have heavy : ¬ size l x < a := fun p => no (Or.inr ⟨hit,p⟩)
    have e : bar (bar x) = x := by funext i; simp [bar]
    refine ⟨⟨bar x,True,False⟩,fun _ t => t,fun _ => fail,fun t => t.elim,?_,
      trivial,.inr (by simpa only [e] using fail)⟩
    have := complement l x
    simp [count]
    omega
  refine ⟨⟨fun _ => False,True,True⟩,fun _ p => False.elim p,
    fun _ => fail,fun _ => hit,?_,trivial,.inl trivial⟩
  simp [count,emptySize]
  omega

theorem overlap (large : a ≤ l.length) (total : mon (answer l u a v))
    (s t : Extra I) (yes : left v s) (no : right u t)
    (small : count l s ≤ a) (few : count l t ≤ l.length-a+1) :
    (s.p ∧ t.p) ∨ (s.q ∧ t.q) ∨ ∃ i, s.raw i ∧ t.raw i := by
  classical
  by_cases p : s.p
  · exact .inl ⟨p,no.1⟩
  by_cases q : t.q
  · exact .inr (.inl ⟨yes.1,q⟩)
  apply Or.inr
  apply Or.inr
  apply Classical.byContradiction
  intro miss
  have rel : sub s.raw (bar t.raw) := fun i h k => miss ⟨i,h,k⟩
  simp only [count,if_pos yes.1,if_pos no.1,if_neg p,if_neg q] at small few
  have arg : answer l u a v s.raw := .inr ⟨yes.2.resolve_left p,by omega⟩
  have comp := complement l t.raw
  rcases total rel arg with good | ⟨_,k⟩
  · exact (no.2.resolve_left q) good
  omega

#print axioms taggedTrue
#print axioms taggedFalse
#print axioms overlap
#print axioms increasing
#print axioms exactAnswer
#print axioms positive
#print axioms persists
#print axioms recovers
end TotalCode
