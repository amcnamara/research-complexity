import Std

/- Local facts for the two physical gate charges. A section is the
   residual function after fixing two distinguished inputs. T can be
   any type of observations of the remaining assignments. -/
namespace OrderedSections

variable {T : Type}

def three (f : Bool → Bool → T) : Prop :=
  f false false ≠ f false true ∧ f false false ≠ f true true ∧ f false true ≠ f true true

-- Within a residue block, observe suffix weights 0, 1, 2 under
-- neutral assignments outside the block.
def pulse (goal shift : Nat) (neg : Bool) : Bool × Bool × Bool :=
  let hit := fun w => (decide ((shift + w) % 3 = goal)) ^^ neg
  (hit 0, hit 1, hit 2)

theorem withinBlock (f : Bool → Bool → T) (observe : T → Bool × Bool × Bool)
    (goal : Nat) (small : goal < 3) (neg : Bool)
    (h₀ : observe (f false false) = pulse goal 0 neg)
    (h₁ : observe (f false true) = pulse goal 1 neg)
    (h₂ : observe (f true true) = pulse goal 2 neg) : three f := by
  have h : pulse goal 0 neg ≠ pulse goal 1 neg ∧
           pulse goal 0 neg ≠ pulse goal 2 neg ∧
           pulse goal 1 neg ≠ pulse goal 2 neg := by
    have hn : goal = 0 ∨ goal = 1 ∨ goal = 2 := by omega
    rcases hn with rfl | rfl | rfl <;> cases neg <;> decide
  rw [← h₀, ← h₁, ← h₂] at h
  exact ⟨fun e => h.1 (congrArg observe e), fun e => h.2.1 (congrArg observe e),
    fun e => h.2.2 (congrArg observe e)⟩

-- Across blocks, observe the true set for AND or the false set for
-- OR after neutralizing the other branches. Project the product.
theorem acrossBlocks {A B : Type} (f : Bool → Bool → T) (observe : T → A → B → Prop)
    (l : Bool → A → Prop) (r : Bool → B → Prop)
    (hl : l false ≠ l true) (hr : r false ≠ r true)
    (ln : ∀ i, ∃ u, l i u) (rn : ∀ j, ∃ v, r j v)
    (rect : ∀ i j u v, observe (f i j) u v ↔ l i u ∧ r j v) : three f := by
  have left (i j : Bool) (u : A) : (∃ v, observe (f i j) u v) ↔ l i u := by
    constructor
    · rintro ⟨v,h⟩
      exact ((rect i j u v).mp h).1
    · intro h
      obtain ⟨v,hv⟩ := rn j
      exact ⟨v,(rect i j u v).mpr ⟨h,hv⟩⟩
  have right (i j : Bool) (v : B) : (∃ u, observe (f i j) u v) ↔ r j v := by
    constructor
    · rintro ⟨u,h⟩
      exact ((rect i j u v).mp h).2
    · intro h
      obtain ⟨u,hu⟩ := ln i
      exact ⟨u,(rect i j u v).mpr ⟨hu,h⟩⟩
  have row (i j : Bool) : f false i ≠ f true j := by
    intro he
    apply hl
    funext u
    exact propext (by rw [← left false i u, ← left true j u, he])
  refine ⟨?_, row false true, row true true⟩
  intro he
  apply hr
  funext v
  exact propext (by rw [← right false false v, ← right false true v, he])

-- A gate with a fixed parent leaves only a unary map on the other wire.
theorem unary (g : Bool → Bool) :
    (∃ c, ∀ i, g i = c) ∨ (∀ i, g i = i) ∨ (∀ i, g i = !i) := by
  cases h₀ : g false <;> cases h₁ : g true
  · exact .inl ⟨false, by intro i; cases i <;> assumption⟩
  · exact .inr (.inl (by intro i; cases i <;> assumption))
  · exact .inr (.inr (by intro i; cases i <;> assumption))
  · exact .inl ⟨true, by intro i; cases i <;> assumption⟩

def signedAnd (a b c x y : Bool) := ((x ^^ a) && (y ^^ b)) ^^ c

theorem controls (a b c : Bool) :
    (∃ i, signedAnd a b c i false = signedAnd a b c i true) ∧
    (∃ j, signedAnd a b c false j = signedAnd a b c true j) := by
  refine ⟨⟨a, ?_⟩, ⟨b, ?_⟩⟩ <;> cases a <;> cases b <;> cases c <;> decide

-- A physical use is a distinct consuming gate, independent of polarity.
variable {V : Type} (gate : V → Prop) (L R : V → V)

def feeds (x g : V) : Prop := gate g ∧ (L g = x ∨ R g = x)

def single (x g : V) : Prop := ∀ h, feeds gate L R x h → h = g

private theorem another {x g : V} (h : ¬ single gate L R x g) :
    ∃ u, feeds gate L R x u ∧ u ≠ g := by
  apply Classical.byContradiction
  intro hc
  apply h
  intro u hu
  apply Classical.byContradiction
  intro ne
  exact hc ⟨u,hu,ne⟩

-- Two settings send the same value through g. On any input on
-- which they disagree, g must be its only consumer.
def relay (x y g : V) (f : Bool → Bool → T) (op : Bool → Bool → Bool) : Prop :=
  ∀ i j i' j', op i j = op i' j' →
    (i = i' ∨ single gate L R x g) → (j = j' ∨ single gate L R y g) →
    f i j = f i' j'

-- Acyclicity is witnessed by rank. Z indexes assignments of all other
-- inputs. The equality holds at every downstream wire, even at a join.
theorem propagate {Z : Type} (x y g root : V) (ox : root ≠ x) (oy : root ≠ y)
    (rank : V → Nat) (down : ∀ v, gate v → rank (L v) < rank v ∧ rank (R v) < rank v)
    (value : V → Bool → Bool → Z → Bool) (op : Bool → Bool → Bool)
    (first : ∀ i j z, value g i j z = op i j)
    (input : ∀ v, ¬gate v → ∀ i j i' j', (v = x → i = i') → (v = y → j = j') →
      value v i j = value v i' j')
    (localGate : ∀ v, gate v → ∃ combine : Bool → Bool → Bool,
      ∀ i j z, value v i j z = combine (value (L v) i j z) (value (R v) i j z)) :
    relay gate L R x y g (value root) op := by
  intro i j i' j' hop hx hy
  have aux : ∀ n v, rank v < n → (v = x → i = i') → (v = y → j = j') →
      value v i j = value v i' j' := by
    intro n
    induction n with
    | zero => intro v hv; omega
    | succ n ih =>
      intro v hv vx vy
      by_cases eq : v = g
      · subst v
        funext z
        rw [first,first,hop]
      by_cases hg : gate v
      · have parent (u : V) (hu : feeds gate L R u v) (lt : rank u < rank v) :
            value u i j = value u i' j' := by
          apply ih u (by omega)
          · intro ux
            exact hx.resolve_right (fun only => eq (only v (ux ▸ hu)))
          · intro uy
            exact hy.resolve_right (fun only => eq (only v (uy ▸ hu)))
        have hl := parent (L v) ⟨hg,.inl rfl⟩ (down v hg).1
        have hr := parent (R v) ⟨hg,.inr rfl⟩ (down v hg).2
        obtain ⟨combine,hc⟩ := localGate v hg
        funext z
        rw [hc,hc,hl,hr]
      · exact input v hg i j i' j' vx vy
  exact aux (rank root + 1) root (by omega) (fun e => False.elim (ox e))
    (fun e => False.elim (oy e))

-- If both inputs feed only g, their four settings can send at most
-- two different values to the rest of the circuit.
theorem full (x y g : V) (f : Bool → Bool → T) (op : Bool → Bool → Bool)
    (h : three f) (pass : relay gate L R x y g f op) :
    ∃ u, u ≠ g ∧ (feeds gate L R x u ∨ feeds gate L R y u) := by
  by_cases hx : single gate L R x g
  · by_cases hy : single gate L R y g
    · have pairs (a b c : Bool) : a = b ∨ a = c ∨ b = c := by
        cases a <;> cases b <;> cases c <;> decide
      rcases pairs (op false false) (op false true) (op true true) with e | e | e
      · exact False.elim (h.1 (pass _ _ _ _ e (.inr hx) (.inr hy)))
      · exact False.elim (h.2.1 (pass _ _ _ _ e (.inr hx) (.inr hy)))
      · exact False.elim (h.2.2 (pass _ _ _ _ e (.inr hx) (.inr hy)))
    · obtain ⟨u,hu,ne⟩ := another gate L R hy
      exact ⟨u,ne,.inr hu⟩
  · obtain ⟨u,hu,ne⟩ := another gate L R hx
    exact ⟨u,ne,.inl hu⟩

-- Each controlling value of one input leaves the other essential.
-- Hence both have other uses. A child of g cannot be both other uses.
theorem deMorgan (x y g c : V) (f : Bool → Bool → T) (op : Bool → Bool → Bool)
    (xy : x ≠ y) (gx : g ≠ x) (gy : g ≠ y) (gc : g ≠ c) (child : feeds gate L R g c)
    (sensX : ∀ j, f false j ≠ f true j) (sensY : ∀ i, f i false ≠ f i true)
    (killX : ∃ i, op i false = op i true) (killY : ∃ j, op false j = op true j)
    (pass : relay gate L R x y g f op) :
    ∃ u, u ≠ g ∧ u ≠ c ∧ g ≠ c ∧ (feeds gate L R x u ∨ feeds gate L R y u) := by
  have hx : ¬ single gate L R x g := by
    intro hs
    obtain ⟨j,hj⟩ := killY
    exact sensX j (pass _ _ _ _ hj (.inr hs) (.inl rfl))
  have hy : ¬ single gate L R y g := by
    intro hs
    obtain ⟨i,hi⟩ := killX
    exact sensY i (pass _ _ _ _ hi (.inl rfl) (.inr hs))
  by_cases hxc : feeds gate L R x c
  · have hyc : ¬ feeds gate L R y c := by
      intro h
      rcases child.2 with hg | hg <;> rcases hxc.2 with hi | hi <;>
        rcases h.2 with hj | hj <;> simp_all
    obtain ⟨u,hu,ne⟩ := another gate L R hy
    exact ⟨u,ne,fun e => hyc (e ▸ hu),gc,.inr hu⟩
  · obtain ⟨u,hu,ne⟩ := another gate L R hx
    exact ⟨u,ne,fun e => hxc (e ▸ hu),gc,.inl hu⟩

#print axioms withinBlock
#print axioms acrossBlocks
#print axioms unary
#print axioms controls
#print axioms propagate
#print axioms full
#print axioms deMorgan

end OrderedSections
