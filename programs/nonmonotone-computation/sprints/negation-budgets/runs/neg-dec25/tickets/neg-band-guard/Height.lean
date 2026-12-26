import Std.Tactic

/-! Guard replacement on an interval. The low cutoff says weight at least a,
the upper cutoff says weight strictly above b. The set s contains positions
already hardwired. Tests are propositions to avoid fixing a representation
for the positive DAG. -/
namespace GuardHeight
open Classical
variable {I : Type}
abbrev Word (I : Type) := I → Prop
abbrev Test (I : Type) := Word I → Prop
def sub (x y : Word I) := ∀ i, x i → y i
def inc (f : Test I) := ∀ ⦃x y⦄, sub x y → f x → f y
def add (x : Word I) (i : I) : Word I := fun k => x k ∨ k = i
def del (x : Word I) (i : I) : Word I := fun k => x k ∧ k ≠ i
def nilSet : Word I := fun _ => False

structure Data (I : Type) where
  a : Test I
  b : Test I
  f : Test I
  g : Test I
  h : Test I
  lo : Test I
  hi : Test I
  fg : ∀ x, g x → (a x ↔ f x)
  fn : ∀ x, ¬ g x → (b x ↔ f x)
  ord : ∀ x, a x → b x
  mf : inc f
  mg : inc g
  mh : inc h
  ml : inc lo
  mu : inc hi

variable (c : Data I)
def band (x : Word I) := c.lo x ∧ ¬ c.hi x

def down : Nat → Word I → Word I → Prop
  | 0, _, x => c.lo x ∧ c.b x
  | d+1, s, x => c.lo x ∧ c.b x ∧
      ¬ c.g (fun i => ¬(s i ∨ down d (add s i) (del x i)))

def up : Nat → Word I → Word I → Prop
  | 0, _, x => c.hi x ∨ c.a x
  | d+1, s, x => c.hi x ∨ c.a x ∨
      ¬ c.g (fun i => ¬(¬ s i ∧ up d (add s i) (add x i)))

-- Chains of d+1 disagreements, including the starting word.
def falls : Nat → Word I → Prop
  | 0, x => band c x ∧ c.g x ∧ ¬ c.h x
  | d+1, x => (band c x ∧ c.g x ∧ ¬ c.h x) ∧ ∃ i, x i ∧ falls d (del x i)
def rises : Nat → Word I → Prop
  | 0, x => band c x ∧ ¬ c.g x ∧ c.h x
  | d+1, x => (band c x ∧ ¬ c.g x ∧ c.h x) ∧ ∃ i, ¬ x i ∧ rises d (add x i)

theorem down_pass {x : Word I} (bx : band c x) (fx : c.f x) (gx : ¬ c.g x)
    (d : Nat) (s : Word I) : down c d s x := by
  have bt := (c.fn x gx).mpr fx
  induction d generalizing s with
  | zero => exact ⟨bx.1,bt⟩
  | succ d ih =>
    refine ⟨bx.1,bt,fun hit => gx (c.mg ?_ hit)⟩
    intro i bad
    apply Classical.byContradiction
    intro absent
    have e : del x i = x := by
      funext k
      exact propext ⟨And.left, fun h => ⟨h, fun eq => absent (eq ▸ h)⟩⟩
    apply bad
    exact Or.inr (e.symm ▸ ih (add s i))

theorem up_fail {x : Word I} (bx : band c x) (fx : ¬ c.f x) (gx : c.g x)
    (d : Nat) (s : Word I) : ¬ up c d s x := by
  have af := mt (c.fg x gx).mp fx
  induction d generalizing s with
  | zero => exact fun h => Or.elim h bx.2 af
  | succ d ih =>
    rintro (big|yes|bad)
    · exact bx.2 big
    · exact af yes
    apply bad
    refine c.mg ?_ gx
    intro i on both
    have e : add x i = x := by
      funext k
      exact propext ⟨fun h => h.elim id (fun eq => eq.symm ▸ on), Or.inl⟩
    exact ih (add s i) (by simpa only [e] using both.2)

-- A surviving false vertex witnesses a strictly descending chain.
theorem down_chain (d : Nat) (s x : Word I) (valid : ∀ i, s i → ¬ x i)
    (cap : ¬ c.hi x) (fx : ¬ c.f x) (hx : ¬ c.h x)
    (pass : down c d s x) : falls c d x := by
  induction d generalizing s x with
  | zero =>
    exact ⟨⟨pass.1,cap⟩, by
      apply Classical.byContradiction
      intro ng
      exact fx ((c.fn x ng).mp pass.2),hx⟩
  | succ d ih =>
    have gx : c.g x := by
      apply Classical.byContradiction
      intro ng
      exact fx ((c.fn x ng).mp pass.2.1)
    refine ⟨⟨⟨pass.1,cap⟩,gx,hx⟩,?_⟩
    apply Classical.byContradiction
    intro no
    apply pass.2.2
    refine c.mg ?_ gx
    intro i on bad
    have le : sub (del x i) x := fun _ p => p.1
    have val : ∀ j, add s i j → ¬ del x i j :=
      fun j p q => p.elim (fun sj => valid j sj q.1) q.2
    exact bad.elim (fun si => valid i si on) fun subpass =>
      no ⟨i,on,ih (add s i) (del x i) val (mt (c.mu le) cap)
        (mt (c.mf le) fx) (mt (c.mh le) hx) subpass⟩

-- A missed true vertex witnesses a strictly ascending chain.
theorem up_chain (d : Nat) (s x : Word I) (valid : sub s x)
    (floor : c.lo x) (fx : c.f x) (hx : c.h x)
    (miss : ¬ up c d s x) : rises c d x := by
  induction d generalizing s x with
  | zero =>
    exact ⟨⟨floor,fun big => miss (.inl big)⟩,
      fun g => miss (.inr ((c.fg x g).mpr fx)),hx⟩
  | succ d ih =>
    have gx : ¬ c.g x := fun g => miss (.inr (.inl ((c.fg x g).mpr fx)))
    refine ⟨⟨⟨floor, fun big => miss (.inl big)⟩,gx,hx⟩,?_⟩
    apply Classical.byContradiction
    intro no
    apply miss
    refine Or.inr (Or.inr (fun g => gx (c.mg ?_ g)))
    intro i bad
    apply Classical.byContradiction
    intro absent
    have le : sub x (add x i) := fun _ p => .inl p
    have val : sub (add s i) (add x i) :=
      fun j p => p.elim (fun sj => .inl (valid j sj)) Or.inr
    apply bad
    refine ⟨fun si => absent (valid i si), ?_⟩
    apply Classical.byContradiction
    intro submiss
    exact no ⟨i,absent,ih (add s i) (add x i) val (c.ml le floor)
      (c.mf le fx) (c.mh le hx) submiss⟩

def lower (d : Nat) (x : Word I) := c.a x ∨ (c.b x ∧ up c d nilSet x)
def upper (d : Nat) (x : Word I) := c.b x ∧ (c.a x ∨ down c d nilSet x)
def clip (z : Prop) (x : Word I) := c.hi x ∨ (c.lo x ∧ z)

theorem transfer (p q : Nat) (noUp : ∀ x, ¬ rises c p x)
    (noDown : ∀ x, ¬ falls c q x) (x : Word I) :
    let l := clip c (lower c p x) x
    let u := clip c (upper c q x) x
    (l → u) ∧ (l ∨ (u ∧ ¬ c.h x) ↔ clip c (c.f x) x) := by
  dsimp only
  by_cases big : c.hi x
  · simp [clip,big]
  by_cases small : c.lo x
  case neg => simp [clip,big,small]
  have bx : band c x := ⟨small,big⟩
  have dc := down_chain c q nilSet x (fun _ s => s.elim) big
  have uc := up_chain c p nilSet x (fun _ s => s.elim) small
  have np := noUp x
  have nq := noDown x
  simp only [clip, big, small, false_or, true_and, lower, upper]
  have order := c.ord x
  by_cases g : c.g x
  · have ag := c.fg x g
    have uf := fun nf => up_fail c bx nf g p nilSet
    by_cases f : c.f x
    · simp [ag.mpr f, order (ag.mpr f),f]
    · have na := mt ag.mp f
      have nd : ¬ (down c q nilSet x ∧ ¬ c.h x) := fun h => nq (dc f h.2 h.1)
      simp [na, uf f, f]
      exact fun _ d => Classical.byContradiction fun h => nd ⟨d,h⟩
  · have bn := c.fn x g
    have dp := fun f => down_pass c bx f g q nilSet
    by_cases f : c.f x
    · have u : c.h x → up c p nilSet x :=
        fun h => Classical.byContradiction fun miss => np (uc f h miss)
      simp [bn.mpr f,dp f,f]
      exact (Classical.em (c.h x)).elim (fun h => .inl (.inr (u h))) Or.inr
    · have nb := mt bn.mp f
      simp [nb, mt order nb, f]

#print axioms down_chain
#print axioms up_chain
#print axioms transfer
end GuardHeight
