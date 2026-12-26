import Std.Tactic

/- Directed disagreements on the entire cube. Height is used only
through the absence of a path with the prescribed number of edges.
The representatives and lists below are predicates on words. -/
namespace GuardCover
open Classical

variable {I : Type}
abbrev W (I : Type) := I → Prop
abbrev Test (I : Type) := W I → Prop

def sub (x y : W I) := ∀ i, x i → y i
def inc (f : Test I) := ∀ ⦃x y⦄, sub x y → f x → f y
def add (x : W I) (i : I) : W I := fun j => x j ∨ j = i
def del (x : W I) (i : I) : W I := fun j => x j ∧ j ≠ i
def join (x y : W I) : W I := fun i => x i ∨ y i
def empty : W I := fun _ => False

def desc (f : Test I) : Nat → W I → Prop
  | 0, x => f x
  | q+1, x => f x ∧ ∃ i, x i ∧ desc f q (del x i)

def asc (f : Test I) : Nat → W I → Prop
  | 0, x => f x
  | p+1, x => f x ∧ ∃ i, ¬ x i ∧ asc f p (add x i)

def extend (u : W I) : Nat → W I → Prop
  | 0, v => u = v
  | p+1, v => u = v ∨ ∃ i, ¬ u i ∧ extend (add u i) p v

def covers (g V : Test I) (q : Nat) :=
  (∀ v, V v → g v) ∧ ∀ x, desc g q x → ∃ v, V v ∧ sub v x

def masks (g terms : Test I) (p : Nat) (v : W I) :=
  g v ∧ ∃ u, terms u ∧ extend u p v

theorem force {g h : Test I} (mh : inc h) (q : Nat) (x : W I)
    (path : desc g q x) (off : ¬ h x) :
    desc (fun y => g y ∧ ¬ h y) q x := by
  induction q generalizing x with
  | zero => exact ⟨path,off⟩
  | succ q ih =>
    obtain ⟨gx,i,on,tail⟩ := path
    exact ⟨⟨gx,off⟩,i,on,ih _ tail (mt (mh (fun _ a => a.1)) off)⟩

theorem raise {g h : Test I} (mg : inc g) (mh : inc h)
    {x : W I} (gx : g x) (p : Nat) (u : W I) (ux : sub u x) (hu : h u)
    (stop : ¬ asc (fun y => ¬ g y ∧ h y) p u) :
    ∃ v, extend u p v ∧ sub v x ∧ g v := by
  induction p generalizing u with
  | zero => exact ⟨u,rfl,ux,by
      apply Classical.byContradiction
      intro miss
      exact stop ⟨miss,hu⟩⟩
  | succ p ih =>
    by_cases gu : g u
    · exact ⟨u,Or.inl rfl,ux,gu⟩
    have step : ∃ i, x i ∧ ¬ u i := by
      apply Classical.byContradiction
      intro no
      exact gu (mg (fun i xi => Classical.byContradiction fun ni => no ⟨i,xi,ni⟩) gx)
    obtain ⟨i,on,off⟩ := step
    have ax : sub (add u i) x := fun j m =>
      m.elim (ux j) (fun eq => eq.symm ▸ on)
    obtain ⟨v,ev,vx,gv⟩ := ih _ ax (mh (fun _ a => Or.inl a) hu)
      (fun tail => stop ⟨⟨gu,hu⟩,i,off,tail⟩)
    exact ⟨v,Or.inr ⟨i,off,ev⟩,vx,gv⟩

theorem build {g h terms : Test I} (mg : inc g) (mh : inc h)
    (list : ∀ x, h x → ∃ u, terms u ∧ h u ∧ sub u x) (p q : Nat)
    (noUp : ∀ x, ¬ asc (fun y => ¬ g y ∧ h y) p x)
    (noDown : ∀ x, ¬ desc (fun y => g y ∧ ¬ h y) q x) :
    covers g (masks g terms p) q := by
  refine ⟨fun _ hv => hv.1, fun x path => ?_⟩
  have hx : h x := Classical.byContradiction fun off =>
    noDown x (force mh q x path off)
  have gx : g x := by
    cases q with
    | zero => exact path
    | succ => exact path.1
  obtain ⟨u,tu,hu,ux⟩ := list x hx
  obtain ⟨v,ev,vx,gv⟩ := raise mg mh gx p u ux hu (noUp u)
  exact ⟨v,⟨gv,u,tu,ev⟩,vx⟩

structure Source (I : Type) where
  a : Test I
  b : Test I
  g : Test I
  f : Test I
  mg : inc g
  mf : inc f
  under : ∀ x, a x → f x
  high : ∀ x, g x → f x → a x
  low : ∀ x, ¬ g x → (b x ↔ f x)

variable (c : Source I)

-- s records all hardwired positions. The negative syntax represents
-- the positive dual of the guard applied to the vector of replies.
def down : Nat → W I → W I → Prop
  | 0, _, x => c.b x
  | q+1, s, x => c.b x ∧ ¬ c.g (fun i => ¬(s i ∨ down q (add s i) (del x i)))

theorem pass {x : W I} (gx : ¬ c.g x) (fx : c.f x) (q : Nat) (s : W I) :
    down c q s x := by
  have bx := (c.low x gx).mpr fx
  induction q generalizing s with
  | zero => exact bx
  | succ q ih =>
    refine ⟨bx,fun on => gx (c.mg ?_ on)⟩
    intro i bad
    apply Classical.byContradiction
    intro off
    have e : del x i = x := by
      funext j
      exact propext ⟨And.left,fun m => ⟨m,fun eq => off (eq ▸ m)⟩⟩
    exact bad (Or.inr (e.symm ▸ ih (add s i)))

theorem survives (q : Nat) (s x : W I) (valid : ∀ i, s i → ¬ x i)
    (no : ¬ c.f x) (yes : down c q s x) : desc c.g q x := by
  induction q generalizing s x with
  | zero => exact Classical.byContradiction fun off => no ((c.low x off).mp yes)
  | succ q ih =>
    have gx : c.g x := Classical.byContradiction fun off =>
      no ((c.low x off).mp yes.1)
    refine ⟨gx,?_⟩
    apply Classical.byContradiction
    intro skip
    apply yes.2
    refine c.mg ?_ gx
    intro i on bad
    have le : sub (del x i) x := fun _ h => h.1
    have ok : ∀ j, add s i j → ¬ del x i j :=
      fun j e p => e.elim (fun sj => valid j sj p.1) p.2
    exact bad.elim (fun si => valid i si on)
      (fun child => skip ⟨i,on,ih _ _ ok (mt (c.mf le) no) child⟩)

def output (V : Test I) (q : Nat) (x : W I) :=
  (c.a x ∨ down c q empty x) ∧ ∀ v, V v → c.a (join x v)

theorem correct {V : Test I} {q : Nat} (cv : covers c.g V q) (x : W I) :
    output c V q x ↔ c.f x := by
  constructor
  · rintro ⟨a|d,checks⟩
    · exact c.under x a
    apply Classical.byContradiction
    intro no
    obtain ⟨v,hv,vx⟩ := cv.2 x (survives c q empty x (fun _ h => h.elim) no d)
    have jx : sub (join x v) x := fun i w => w.elim id (vx i)
    exact no (c.mf jx (c.under _ (checks v hv)))
  · intro fx
    constructor
    · by_cases gx : c.g x
      · exact Or.inl (c.high x gx fx)
      · exact Or.inr (pass c gx fx q empty)
    · intro v hv
      exact c.high _ (c.mg (fun _ h => Or.inr h) (cv.1 v hv))
        (c.mf (fun _ h => Or.inl h) fx)

theorem eliminate {h terms : Test I} (mh : inc h)
    (list : ∀ x, h x → ∃ u, terms u ∧ h u ∧ sub u x) (p q : Nat)
    (noUp : ∀ x, ¬ asc (fun y => ¬ c.g y ∧ h y) p x)
    (noDown : ∀ x, ¬ desc (fun y => c.g y ∧ ¬ h y) q x) (x : W I) :
    output c (masks c.g terms p) q x ↔ c.f x :=
  correct c (build c.mg mh list p q noUp noDown) x

theorem charge (a b g s N J v : Nat) (ha : a+1 ≤ s) (hb : b ≤ s)
    (hg : g+1 ≤ s) (hj : J ≤ N) (hn : 1 ≤ N) :
    b*N+(g+1)*J+(a+1)*(v+1) ≤ 3*s*(N+v) := by
  calc
    _ ≤ s*N+s*J+s*(v+1) := Nat.add_le_add
       (Nat.add_le_add (Nat.mul_le_mul_right _ hb) (Nat.mul_le_mul_right _ hg))
       (Nat.mul_le_mul_right _ ha)
    _ = s*(N+J+(v+1)) := by simp only [Nat.mul_add]
    _ ≤ s*(3*(N+v)) := Nat.mul_le_mul_left _ (by omega)
    _ = _ := by rw [← Nat.mul_assoc, Nat.mul_comm s 3]

#print axioms build
#print axioms survives
#print axioms correct
#print axioms eliminate
#print axioms charge
end GuardCover
