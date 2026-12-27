import Std

/- Fix any edge and any assignment outside it. Use Prop for the
   Boolean values. The original and replacement words need not be
   comparable in the two-dimensional cube. -/
namespace SixEdge

abbrev Bit := Prop → Prop → Prop
def rising (p : Bit) : Prop :=
  ∀ x y u v, (x → u) → (y → v) → p x y → p u v

structure Square where
  A : Bit
  D : Bit
  G : Bit
  f : Bit
  guard : rising G
  answer : rising f
  high : ∀ x y, G x y → (f x y ↔ A x y)
  low : ∀ x y, ¬G x y → (f x y ↔ D x y)

def single (a d t : Prop) : Prop := (a → t) ∧ (t → d)
def pair (x y a d t u : Prop) : Prop :=
  (¬x → ¬y → a → t ∨ u) ∧ (x → y → t → u → d)

theorem safe (s : Square) (x y t u : Prop)
    (off : ¬s.A x y) (on : s.D x y)
    (first : single (s.A True y) (s.D False y) t)
    (second : single (s.A x True) (s.D x False) u)
    (both : pair x y (s.A True True) (s.D False False) t u) :
    s.G (¬t) (¬u) ↔ s.G x y := by
  constructor
  · intro new
    apply Classical.byContradiction
    intro old
    have yes := (s.low x y old).mpr on
    have above (a b : Prop) (xa : x → a) (yb : y → b)
        (ta : ¬t → a) (ub : ¬u → b) : s.A a b :=
      (s.high a b (s.guard _ _ _ _ ta ub new)).mp (s.answer _ _ _ _ xa yb yes)
    by_cases tx : ¬t → x
    · by_cases uy : ¬u → y
      · exact off (above x y id id tx uy)
      · exact uy fun nu => False.elim (nu (second.1
          (above x True id (fun _ => trivial) tx (fun _ => trivial))))
    · by_cases uy : ¬u → y
      · exact tx fun nt => False.elim (nt (first.1
          (above True y (fun _ => trivial) id (fun _ => trivial) uy)))
      · have a := above True True (fun _ => trivial) (fun _ => trivial)
          (fun _ => trivial) (fun _ => trivial)
        rcases both.1 (fun hx => tx (fun _ => hx)) (fun hy => uy (fun _ => hy)) a with ht|hu
        · exact tx fun nt => False.elim (nt ht)
        · exact uy fun nu => False.elim (nu hu)
  · intro old
    apply Classical.byContradiction
    intro new
    have below (a b : Prop) (ax : a → x) (by' : b → y)
        (at' : a → ¬t) (bu : b → ¬u) (d : s.D a b) : False := by
      have ng : ¬s.G a b := fun g => new (s.guard _ _ _ _ at' bu g)
      exact off ((s.high x y old).mp (s.answer _ _ _ _ ax by' ((s.low a b ng).mpr d)))
    by_cases xt : x ∧ t
    · by_cases yu : y ∧ u
      · exact below False False False.elim False.elim False.elim False.elim
          (both.2 xt.1 yu.1 xt.2 yu.2)
      · exact below False y False.elim id False.elim
          (fun hy hu => yu ⟨hy,hu⟩) (first.2 xt.2)
    · by_cases yu : y ∧ u
      · exact below x False id False.elim (fun hx ht => xt ⟨hx,ht⟩)
          False.elim (second.2 yu.2)
      · exact below x y id id (fun hx ht => xt ⟨hx,ht⟩)
          (fun hy hu => yu ⟨hy,hu⟩) on

/- A vertex holds its bit and the two single-coordinate evaluations.
   A link holds A with both bits high, D with both bits low. -/
structure Vertex where
  x : Prop
  a : Prop
  d : Prop
  zero : ¬x → d
  one : x → ¬a

structure Link (v w : Vertex) where
  a : Prop
  d : Prop
  more : v.a → a
  none : ¬v.x → ¬w.x → d
  full : v.x → w.x → ¬a

variable {v w : Vertex}
def route (p : Link v w) := v.d ∧ p.a

theorem oneLink (p : Link v w) (other : Prop) :
    single v.a v.d (route p) ∧ pair v.x w.x p.a p.d (route p) other := by
  have compatible (a : v.a) := v.zero fun x => v.one x a
  exact ⟨⟨fun a => ⟨compatible a, p.more a⟩, And.left⟩,
    fun nx _ a => Or.inl ⟨v.zero nx,a⟩,
    fun x y t _ => False.elim (p.full x y t.2)⟩

theorem spare (v : Vertex) : single v.a v.d v.a :=
  ⟨id, fun a => v.zero fun x => v.one x a⟩

-- u and v are the two centers. The same center rules serve every tip.
variable {u i : Vertex}
def center (u v : Vertex) := v.d ∧ (v.a ∨ u.x)
def tip (p : Link i u) (q : Link i v) := i.d ∧ (p.a ∨ (q.a ∧ p.d))

theorem fan (base : Link u v) (p : Link i u) (q : Link i v) :
    single u.a u.d (route base) ∧
    single v.a v.d (center u v) ∧
    single i.a i.d (tip p q) ∧
    pair u.x v.x base.a base.d (route base) (center u v) ∧
    pair i.x u.x p.a p.d (tip p q) (route base) ∧
    pair i.x v.x q.a q.d (tip p q) (center u v) := by
  obtain ⟨su,uv⟩ := oneLink base (center u v)
  refine ⟨su, ⟨fun a => ⟨(spare v).2 a, .inl a⟩, And.left⟩,
    ⟨fun a => ⟨(spare i).2 a, .inl (p.more a)⟩, And.left⟩, uv, ?_, ?_⟩
  · constructor
    · exact fun ni _ a => .inl ⟨i.zero ni, .inl a⟩
    · intro hi hu t _
      exact t.2.elim (fun a => False.elim (p.full hi hu a)) And.right
  · constructor
    · intro ni nv a
      by_cases hu : u.x
      · exact .inr ⟨v.zero nv,.inr hu⟩
      · exact .inl ⟨i.zero ni,.inr ⟨a,p.none ni hu⟩⟩
    · intro hi hv t c
      have hu := c.2.resolve_left (v.one hv)
      exact False.elim (t.2.elim (p.full hi hu) (fun e => q.full hi hv e.1))

#print axioms safe
#print axioms oneLink
#print axioms spare
#print axioms fan
end SixEdge
