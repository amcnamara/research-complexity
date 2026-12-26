import Std

/-!
One fixed input pair. A is the actual descent relation, with a public
two-slot assignment port into each target. B is the one-step partial
injection from w+p slots into w. Rows 0 through J are ordinary rows.
The only higher rows consist of two extra vertices per possible label.
-/
namespace Cascade
abbrev Rel := Nat → Nat → Prop
abbrev Port := Nat → Nat → Nat

def Single (a : Rel) := ∀ {x y z}, a x y → a x z → y = z
def Injects (b : Rel) := ∀ {x y z}, b x z → b y z → x = y

structure Ports (a : Rel) (port : Port) : Prop where
  small : ∀ {x y}, a x y → port x y < 2
  distinct : ∀ {x y z}, a x z → a y z → port x z = port y z → x = y

structure Node where
  v : Nat
  r : Nat
  i : Nat

variable {a b : Rel} {port : Port} {ok : Nat → Prop}
variable {p w n J f : Nat}

def Live (p w n J f : Nat) (x : Node) : Prop :=
  x.v < n ∧
  ((x.r ≤ J ∧ x.i < w + x.r * p) ∨
   (x.v = 0 ∧ J < x.r ∧ x.r ≤ J+2 ∧ 2*w < x.i ∧ x.i ≤ 2*w+f))

def Shrink (p w : Nat) (b : Rel) (i j : Nat) : Prop :=
  (i < w+p ∧ j < w ∧ b i j) ∨ (w+p ≤ i ∧ i = j+p)

def Step (p w J : Nat) (a b : Rel) (port : Port) (ok : Nat → Prop)
    (x y : Node) : Prop :=
  (x.r ≤ J ∧ x.r = y.r+1 ∧ x.v = y.v ∧ Shrink p w b x.i y.i) ∨
  (x.r = 0 ∧ y.r = J ∧ a x.v y.v ∧ y.i = port x.v y.v * w + x.i) ∨
  (J < x.r ∧ x.r = y.r+1 ∧ x.v = y.v ∧ x.i = y.i ∧
    (J+1 < x.r ∨ ¬ ok (x.i-(2*w+1))))

private theorem eqNode {x y : Node}
    (h : x.v = y.v ∧ x.r = y.r ∧ x.i = y.i) : x = y := by
  cases x
  cases y
  simp_all only [Node.mk.injEq]

private theorem portBand {l i : Nat} (hl : l < 2) (hi : i < w) : l*w+i < 2*w := by
  have := Nat.mul_le_mul_right w (show l+1 ≤ 2 from hl)
  rw [Nat.succ_mul] at this
  omega

private theorem samePort {l k i j : Nat} (hi : i < w) (hj : j < w)
    (he : l*w+i = k*w+j) : l = k := by
  rcases Nat.lt_trichotomy l k with h|h|h
  · have := Nat.mul_le_mul_right w (show l+1 ≤ k from h)
    rw [Nat.succ_mul] at this
    omega
  · exact h
  · have := Nat.mul_le_mul_right w (show k+1 ≤ l from h)
    rw [Nat.succ_mul] at this
    omega

private theorem bottom {x : Node} (h : Live p w n J f x)
    (hr : x.r = 0) : x.i < w := by
  rcases h.2 with ⟨_, hi⟩|⟨_, _, _⟩
  · simpa [hr] using hi
  · omega

theorem uniqueNext (fa : Single a) (fb : Single b) {x y z : Node}
    (hy : Step p w J a b port ok x y) (hz : Step p w J a b port ok x z) :
    y = z := by
  apply eqNode
  rcases hy with ⟨_, _, _, h⟩|⟨_, _, e, _⟩|⟨_, _, _, _, _⟩ <;>
    rcases hz with ⟨_, _, _, h'⟩|⟨_, _, e', _⟩|⟨_, _, _, _, _⟩
  · rcases h with ⟨_, _, s⟩|⟨_, _⟩ <;>
      rcases h' with ⟨_, _, t⟩|⟨_, _⟩
    · have := fb s t
      omega
    all_goals omega
  · omega
  · omega
  · omega
  · have he := fa e e'
    have hmul : port x.v y.v * w = port x.v z.v * w := by rw [he]
    omega
  all_goals omega

theorem uniquePrior (ib : Injects b) (pa : Ports a port) {x y z : Node}
    (hx : Live p w n J f x) (hy : Live p w n J f y)
    (ex : Step p w J a b port ok x z) (ey : Step p w J a b port ok y z) :
    x = y := by
  apply eqNode
  rcases ex with ⟨_, _, _, h⟩|⟨rx, _, e, _⟩|⟨_, _, _, _, _⟩ <;>
    rcases ey with ⟨_, _, _, h'⟩|⟨ry, _, e', _⟩|⟨_, _, _, _, _⟩
  · rcases h with ⟨_, _, s⟩|⟨_, _⟩ <;>
      rcases h' with ⟨_, _, t⟩|⟨_, _⟩
    · have := ib s t
      omega
    all_goals omega
  · omega
  · omega
  · omega
  · have eq : port x.v z.v = port y.v z.v :=
      samePort (bottom hx rx) (bottom hy ry) (by omega)
    have := pa.distinct e e' eq
    have hmul : port x.v z.v * w = port y.v z.v * w := by rw [eq]
    omega
  · have := portBand (pa.small e) (bottom hx rx)
    rcases hy.2 with ⟨_, _⟩|⟨_, _, _, _, _⟩ <;> omega
  · omega
  · have := portBand (pa.small e') (bottom hy ry)
    rcases hx.2 with ⟨_, _⟩|⟨_, _, _, _, _⟩ <;> omega
  · omega

def level (J : Nat) (rank : Nat → Nat) (x : Node) := rank x.v * (J+3) + x.r

theorem decrease (rank : Nat → Nat)
    (down : ∀ u v, a u v → rank v < rank u) {x y : Node}
    (e : Step p w J a b port ok x y) :
    level J rank y < level J rank x := by
  unfold level
  rcases e with ⟨_, _, eq, _⟩|⟨_, _, h, _⟩|⟨_, _, eq, _⟩
  · rw [eq]
    omega
  · have := Nat.mul_le_mul_right (J+3) (show rank y.v + 1 ≤ rank x.v from down _ _ h)
    rw [Nat.succ_mul] at this
    omega
  · rw [eq]
    omega

def root (w J : Nat) : Node := ⟨0,J,2*w⟩

variable (hn : 0 < n) (space : 2*w+f < w+J*p)

include hn space in
theorem properRoot (pw : p ≤ w) (pa : Ports a port) :
    Live p w n J f (root w J) ∧
    (∀ x, Live p w n J f x → ¬ Step p w J a b port ok x (root w J)) ∧
    ∃ y, Live p w n J f y ∧ Step p w J a b port ok (root w J) y := by
  refine ⟨⟨hn, Or.inl ⟨Nat.le_refl _, by simp only [root]; omega⟩⟩, ?_, ?_⟩
  · intro x hx e
    simp only [Step, root] at e
    rcases e with ⟨_, _, _⟩|⟨rx, _, h, _⟩|⟨_, _, _, _, _⟩
    · omega
    · have := portBand (pa.small h) (bottom hx rx)
      omega
    · rcases hx.2 with ⟨_, _⟩|⟨_, _, _, _, _⟩ <;> omega
  · cases J with
    | zero => simp at space; omega
    | succ l =>
      rw [Nat.succ_mul l p] at space
      refine ⟨⟨0,l,2*w-p⟩, ⟨hn, Or.inl ⟨Nat.le_succ l, ?_⟩⟩,
        Or.inl ⟨Nat.le_refl _, rfl, rfl, Or.inr ⟨?_, ?_⟩⟩⟩ <;> simp only [root] <;> omega

def Sink (p w n J f : Nat) (a b : Rel) (port : Port) (ok : Nat → Prop) (x : Node) :=
  ∀ y, Live p w n J f y → ¬ Step p w J a b port ok x y

-- okA and okB are the validity predicates on the two lists of fixed labels.
def Valid (p w J : Nat) (okA okB ok : Nat → Prop) (x : Node) : Prop :=
  (x.r = 0 ∧ okA x.v) ∨
  (0 < x.r ∧ x.r ≤ J ∧ x.i < w+p ∧ okB x.i) ∨
  (x.r = J+1 ∧ ok (x.i-(2*w+1)))

include hn space in
theorem sinks (pa : Ports a port) (okA okB : Nat → Prop)
    (ca : ∀ v, v < n → (¬ ∃ u, u < n ∧ a v u) → okA v)
    (cb : ∀ i, i < w+p → (¬ ∃ j, j < w ∧ b i j) → okB i)
    (x : Node) (hx : Live p w n J f x) (sink : Sink p w n J f a b port ok x) :
    Valid p w J okA okB ok x := by
  obtain ⟨hv, hx⟩ := hx
  rcases hx with ⟨hr, hi⟩|⟨vx, hr, hr', hi, hi'⟩
  · cases he : x.r with
    | zero =>
      simp [he] at hi
      refine Or.inl ⟨he, ca _ hv ?_⟩
      rintro ⟨u, hu, e⟩
      have bound := portBand (pa.small e) hi
      apply sink ⟨u,J,port x.v u * w+x.i⟩
      · exact ⟨hu, Or.inl ⟨Nat.le_refl _, by simp only; omega⟩⟩
      · exact Or.inr (Or.inl ⟨he, rfl, e, rfl⟩)
    | succ l =>
      rw [he, Nat.succ_mul] at hi
      have absent : ∀ j, j < w+l*p → ¬ Shrink p w b x.i j := by
        intro j hj e
        exact sink ⟨x.v,l,j⟩ ⟨hv, Or.inl ⟨by simp only; omega, hj⟩⟩
          (Or.inl ⟨hr, he, rfl, e⟩)
      have first : x.i < w+p := by
        apply Nat.lt_of_not_ge
        intro h
        exact absent (x.i-p) (by omega) (Or.inr ⟨h, by omega⟩)
      refine Or.inr (Or.inl ⟨by omega, hr, first, cb _ first ?_⟩)
      rintro ⟨j, hj, e⟩
      exact absent j (by omega) (Or.inl ⟨first,hj,e⟩)
  · have h : ¬ (J+1 < x.r ∨ ¬ ok (x.i-(2*w+1))) := by
      intro t
      apply sink ⟨0,x.r-1,x.i⟩
      · refine ⟨hn, ?_⟩
        by_cases h1 : x.r = J+1
        · apply Or.inl
          simp only [h1, Nat.add_sub_cancel]
          omega
        · refine Or.inr ⟨rfl, ?_⟩
          simp only
          omega
      · exact Or.inr (Or.inr ⟨hr, by simp only; omega, vx, rfl, t⟩)
    have low := Nat.le_of_not_gt (show ¬ J+1 < x.r from fun h1 => h (Or.inl h1))
    exact Or.inr (Or.inr ⟨by omega, Classical.byContradiction (fun h1 => h (Or.inr h1))⟩)

-- Every valid label occurs even if only sinks with incoming edges are counted.
include hn in
theorem complete (t : Nat) (ht : t < f) (good : ok t) :
    ∃ x y, Live p w n J f x ∧ Live p w n J f y ∧
      Step p w J a b port ok x y ∧ Sink p w n J f a b port ok y ∧
      y.r = J+1 ∧ y.i-(2*w+1) = t := by
  refine ⟨⟨0,J+2,2*w+1+t⟩, ⟨0,J+1,2*w+1+t⟩, ?_, ?_, ?_, ?_, rfl, by simp only; omega⟩
  · refine ⟨hn, Or.inr ⟨rfl,?_⟩⟩
    simp only
    omega
  · refine ⟨hn, Or.inr ⟨rfl,?_⟩⟩
    simp only
    omega
  · exact Or.inr (Or.inr ⟨by simp, rfl, rfl, rfl, Or.inl (by simp)⟩)
  · intro z _ e
    have eq : 2*w+1+t-(2*w+1) = t := by omega
    simp [Step, eq, good] at e
    omega

#print axioms uniqueNext
#print axioms uniquePrior
#print axioms decrease
#print axioms properRoot
#print axioms sinks
#print axioms complete

end Cascade
