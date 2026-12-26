import Std

/-!
A circuit is a telescope. After a gate, none names its fresh wire, and
some i still names wire i. There is no restriction on reuse. The initial
context may contain fixed constant wires. The theorem does not depend on
the particular choice of constants.
-/

namespace Prefix
inductive Net : Type → Type 1 where
  | read {I} (a : I) : Net I
  | bin {I} (meet : Bool) (a b : I) (rest : Net (Option I)) : Net I
  | inv {I} (a : I) (rest : Net (Option I)) : Net I

variable {I J : Type}

def extend (v : I → Bool) (b : Bool) : Option I → Bool
  | none => b
  | some i => v i

def op (meet a b : Bool) := if meet then a && b else a || b

def maj (a b y : Bool) := (a && b) || ((a || b) && y)

def up (v w : I → Bool) := ∀ i, v i = true → w i = true

theorem opUp {a b c d : Bool} (m : Bool) (h : a = true → c = true)
    (k : b = true → d = true) : op m a b = true → op m c d = true := by
  cases m <;> simp [op] <;> intro p
  · exact p.imp h k
  · exact fun q => ⟨h p,k q⟩

theorem majUp {a b c d x y : Bool} (h : a = true → c = true)
    (k : b = true → d = true) (l : x = true → y = true) :
    maj a b x = true → maj c d y = true := by
  simp [maj]
  exact Or.imp (fun p => ⟨h p.1, k p.2⟩) (fun p => ⟨p.1.imp h k, l p.2⟩)

theorem extendUp {v w : I → Bool} (h : up v w) {a b : Bool}
    (p : a = true → b = true) : up (extend v a) (extend w b) := by
  rintro (_|i)
  · exact p
  · exact h i

namespace Net

def eval {I : Type} : Net I → (I → Bool) → Bool
  | .read a, v => v a
  | .bin m a b r, v => r.eval (extend v (op m (v a) (v b)))
  | .inv a r, v => r.eval (extend v (!(v a)))

def size {I : Type} : Net I → Nat
  | .read _ => 0
  | .bin _ _ _ r | .inv _ r => r.size + 1

def neg {I : Type} : Net I → Nat
  | .read _ => 0
  | .bin _ _ _ r => r.neg
  | .inv _ r => r.neg + 1

def first {I : Type} : Net I → (I → Bool) → Bool
  | .read _, _ => false
  | .bin m a b r, v => r.first (extend v (op m (v a) (v b)))
  | .inv a _, v => v a

theorem firstUp (c : Net I) {v w : I → Bool} (h : up v w) :
    c.first v = true → c.first w = true := by
  induction c with
  | read => simp [first]
  | bin m a b r ih => exact ih (extendUp h (opUp m (h a) (h b)))
  | inv a => exact h a

def rewire {I J : Type} : Net I → (I → J) → Net J
  | .read a, e => .read (e a)
  | .bin m a b r, e => .bin m (e a) (e b) (r.rewire (Option.map e))
  | .inv a r, e => .inv (e a) (r.rewire (Option.map e))

theorem extComp (e : I → J) (v : J → Bool) (b : Bool) :
    extend v b ∘ Option.map e = extend (v ∘ e) b := by
  funext i
  cases i <;> rfl

theorem rewireSpec (c : Net I) (e : I → J) (v : J → Bool) :
    (c.rewire e).eval v = c.eval (v ∘ e) ∧
    (c.rewire e).size = c.size ∧ (c.rewire e).neg = c.neg := by
  induction c generalizing J with
  | read => exact ⟨rfl,rfl,rfl⟩
  | bin m a b r ih =>
    obtain ⟨x,y,z⟩ := ih (Option.map e) (extend v (op m (v (e a)) (v (e b))))
    rw [extComp] at x
    exact ⟨x,congrArg Nat.succ y,z⟩
  | inv a r ih =>
    obtain ⟨x,y,z⟩ := ih (Option.map e) (extend v (!(v (e a))))
    rw [extComp] at x
    exact ⟨x,congrArg Nat.succ y,congrArg Nat.succ z⟩

-- Append four gates without unfolding any earlier gate.
def wrap {I : Type} : Net I → I → I → Net I
  | .read y, a, b =>
    .bin true a b (.bin false (some a) (some b)
      (.bin true none (some (some y))
        (.bin false (some (some none)) none (.read none))))
  | .bin m a b r, u, z => .bin m a b (r.wrap (some u) (some z))
  | .inv a r, u, z => .inv a (r.wrap (some u) (some z))

theorem wrapSpec (c : Net I) (a b : I) (v : I → Bool) :
    (c.wrap a b).eval v = maj (v a) (v b) (c.eval v) ∧
    (c.wrap a b).size = c.size + 4 ∧ (c.wrap a b).neg = c.neg := by
  induction c with
  | read => exact ⟨rfl,rfl,rfl⟩
  | bin m i j r ih =>
    obtain ⟨x,y,z⟩ := ih (some a) (some b) (extend v (op m (v i) (v j)))
    exact ⟨x,congrArg Nat.succ y,z⟩
  | inv i r ih =>
    obtain ⟨x,y,z⟩ := ih (some a) (some b) (extend v (!(v i)))
    exact ⟨x,congrArg Nat.succ y,congrArg Nat.succ z⟩

def splitAt {I J : Type} : Net I → (I → J) → J → Net J
  | .read a, e, _ => .read (e a)
  | .bin m a b r, e, z =>
    .bin m (e a) (e b) (r.splitAt (Option.map e) (some z))
  | .inv a r, e, z => (r.rewire (fun i => i.elim z e)).wrap (e a) z

theorem splitSpec (c : Net I) (e : I → J) (z : J) (v : J → Bool) (h : 0 < c.neg) :
    (c.splitAt e z).eval v = maj (c.first (v ∘ e)) (v z) (c.eval (v ∘ e)) ∧
    (c.splitAt e z).size = c.size + 3 ∧ (c.splitAt e z).neg + 1 = c.neg := by
  induction c generalizing J with
  | read => simp [neg] at h
  | bin m a b r ih =>
    obtain ⟨x,y,w⟩ := ih (Option.map e) (some z)
      (extend v (op m (v (e a)) (v (e b)))) h
    rw [extComp] at x
    exact ⟨x,congrArg Nat.succ y,w⟩
  | inv a r =>
    let u : Option _ → J := fun i => i.elim z e
    obtain ⟨x,y,w⟩ := (r.rewire u).wrapSpec (e a) z v
    obtain ⟨x',y',w'⟩ := r.rewireSpec u v
    have hv : v ∘ u = extend (v ∘ e) (v z) := by
      funext i
      cases i <;> rfl
    rw [x',hv] at x
    rw [y'] at y
    rw [w'] at w
    refine ⟨x.trans ?_, y, congrArg Nat.succ w⟩
    change _ = maj (v (e a)) (v z) (r.eval (extend (v ∘ e) (!(v (e a)))))
    cases v (e a) <;> cases v z <;> simp [maj]

-- Replay the prefix through its first NOT, then call a redesigned continuation.
def plug {I J : Type} : Net I → (J → I) → Net (Option J) → Net I
  | .read a, _, _ => .read a
  | .bin m a b r, e, d => .bin m a b (r.plug (some ∘ e) d)
  | .inv a _, e, d => .inv a (d.rewire (Option.map e))

theorem plugSpec (c : Net I) (e : J → I) (d : Net (Option J))
    (v : I → Bool) (h : 0 < c.neg) :
    (c.plug e d).eval v = d.eval (extend (v ∘ e) (!c.first v)) ∧
    (c.plug e d).size ≤ c.size + d.size ∧ (c.plug e d).neg = d.neg + 1 := by
  induction c with
  | read => simp [neg] at h
  | bin m a b r ih =>
    obtain ⟨x,y,w⟩ := ih (some ∘ e) (extend v (op m (v a) (v b))) h
    exact ⟨x, by simp only [plug, size]; omega,w⟩
  | inv a r =>
    obtain ⟨x,y,w⟩ := d.rewireSpec (Option.map e) (extend v (!(v a)))
    rw [extComp] at x
    exact ⟨x, by simp only [plug, size]; omega,congrArg Nat.succ w⟩

def inc (c : Net I) (D : (I → Bool) → Prop) :=
  ∀ ⦃v w⦄, D v → D w → up v w → c.eval v = true → c.eval w = true

def liftD (D : (I → Bool) → Prop) (v : Option I → Bool) := D (v ∘ some)

theorem splitInc {c : Net I} {D : (I → Bool) → Prop} (h : c.inc D) (p : 0 < c.neg) :
    (c.splitAt some none).inc (liftD D) := by
  intro v w dv dw hle
  have rel : up (v ∘ some) (w ∘ some) := fun i => hle (some i)
  rw [(splitSpec c some none v p).1, (splitSpec c some none w p).1]
  exact majUp (c.firstUp rel) (hle none) (h dv dw rel)

def Context (I : Type) : Nat → Type
  | 0 => I
  | k+1 => Context (Option I) k

def domain {I : Type} (D : (I → Bool) → Prop) :
    (k : Nat) → (Context I k → Bool) → Prop
  | 0 => D
  | k+1 => domain (liftD D) k

-- This mechanical replay bound allows recomputing the prefix at each call.
-- Sharing the original prefix across calls gives the sharper hand bound.
theorem reduce (k : Nat) (c : Net I) (D : (I → Bool) → Prop)
    (ok : c.inc D) (h : k ≤ c.neg) :
    ∃ g : Net (Context I k), g.inc (domain D k) ∧
    g.size = c.size + 3*k ∧ g.neg + k = c.neg ∧
    ∀ d : Net (Context I k), (∀ v, domain D k v → d.eval v = g.eval v) →
      ∃ r : Net I, (∀ v, D v → r.eval v = c.eval v) ∧
        r.size ≤ d.size + k * (c.size + 3*k) ∧ r.neg = d.neg + k := by
  induction k generalizing I with
  | zero =>
    refine ⟨c,ok,by simp,by simp,?_⟩
    exact fun d hd => ⟨d,hd,by simp,by simp⟩
  | succ k ih =>
    have pos : 0 < c.neg := by omega
    obtain ⟨_,sz,ng⟩ := c.splitSpec some none (fun _ => true) pos
    obtain ⟨g,mg,sg,ng',back⟩ := ih _ _ (splitInc ok pos) (by omega)
    refine ⟨g,mg,by omega,by omega,?_⟩
    intro d hd
    obtain ⟨r,hr,sr,nr⟩ := back d hd
    obtain ⟨_,st,nt⟩ := c.plugSpec id r (fun _ => true) pos
    refine ⟨c.plug id r,?_,?_,by omega⟩
    · intro v dv
      let w := extend v (!c.first v)
      rw [(c.plugSpec id r v pos).1]
      change r.eval w = _
      rw [hr w dv,(c.splitSpec some none w pos).1]
      change maj (c.first v) (!c.first v) (c.eval v) = c.eval v
      cases c.first v <;> simp [maj]
    · rw [sz] at sr
      rw [Nat.succ_mul, Nat.mul_succ 3]
      have a : c.size + 3 + 3*k = c.size + (3*k+3) := by omega
      rw [a] at sr
      omega

#print axioms splitSpec
#print axioms plugSpec
#print axioms splitInc
#print axioms reduce

end Net
end Prefix
