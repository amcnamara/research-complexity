import Std

/-! Semantic proof of the two directions of the separator transfer.
The size estimates and the graph lower bound are separate hand arguments. -/
namespace Directions

inductive Role | tip | mid | a | b | c deriving DecidableEq
open Role
def shape (t : Role → Prop) :=
  ¬ (t tip ∧ (t a ∨ t b ∨ t c)) ∧ ¬ (t mid ∧ (t b ∨ t c)) ∧ ¬ (t a ∧ t b ∧ t c)

def rev (z : List Role → Role → Prop) :=
  ∀ (l k : List Role), (∀ i, i ∈ l → i ∈ k) → ∀ i, z k i → z l i

def valid (z : List Role → Role → Prop) (l : List Role) :=
  (∃ i, i ∈ l ∧ z l i) ∧ shape (fun i => i ∈ l ∨ z l i)

def live (l : List Role) := shape (fun i => i ∈ l) ∧
  (mid ∈ l ∨ a ∈ l ∨ b ∈ l ∨ c ∈ l)

-- A triangle consumes all three choices, forcing the direction of its tail.
theorem force (z : List Role → Role → Prop) (anti : rev z)
    (pass : ∀ l, live l → valid z l) : ¬z [mid] tip := by
  have edge (i j : Role) (ok : live [i,j]) : z [i] j ∨ z [j] i := by
    obtain ⟨k, hk, keep⟩ := (pass [i,j] ok).1
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hk
    rcases hk with e | e
    · subst k
      exact Or.inr (anti [j] [i,j] (by simp) i keep)
    · subst k
      exact Or.inl (anti [i] [i,j] (by simp) j keep)
  have atA := (pass [a] (by simp [live, shape])).2
  have atB := (pass [b] (by simp [live, shape])).2
  have atC := (pass [c] (by simp [live, shape])).2
  have atM := (pass [mid] (by simp [live, shape])).2
  have notM : ¬z [a] mid := by
    intro m
    have ba := (edge a b (by simp [live, shape])).resolve_left fun ab =>
      atA.2.1 ⟨.inr m, .inl (.inr ab)⟩
    have ca := (edge a c (by simp [live, shape])).resolve_left fun ac =>
      atA.2.1 ⟨.inr m, .inr (.inr ac)⟩
    rcases edge b c (by simp [live, shape]) with bc | cb
    · exact atB.2.2 ⟨.inr ba, .inl (by simp), .inr bc⟩
    · exact atC.2.2 ⟨.inr ca, .inr cb, .inl (by simp)⟩
  have ma := (edge mid a (by simp [live, shape])).resolve_right notM
  exact fun t => atM.1 ⟨.inr t, .inl (.inr ma)⟩

inductive Tag | J | A | B | C | I | P | R | W | T deriving DecidableEq
open Tag
abbrev Tags := Tag → Prop
def left (t : Tags) : Role → Prop
  | tip => t I | mid => t J | a => t A | b => t B | c => t C
def right (t : Tags) : Role → Prop
  | tip => t P | mid => t I | a => t R | b => t W | c => t T
def hasL (t : Tags) := t J ∨ t A ∨ t B ∨ t C
def hasR (t : Tags) := t P ∨ t I ∨ t R ∨ t W ∨ t T

abbrev Bank (α : Type) := α → Bool → Prop
def cover {α} (x : Bank α) := ∀ k, x k false ∨ x k true
def dup {α} (x : Bank α) := ∃ k, x k false ∧ x k true
def code {α} (x : Bank α) := cover x ∧ ¬dup x

structure Word (U L Rg : Type) where
  u : U → Prop
  pos : Bank L
  neg : Bank Rg
  t : Tags

variable {U L Rg : Type}
abbrev Vec (U L Rg : Type) := Word U L Rg → Word U L Rg
def sub (x y : Word U L Rg) :=
  (∀ d, x.u d → y.u d) ∧ (∀ k v, x.pos k v → y.pos k v) ∧
  (∀ k v, x.neg k v → y.neg k v) ∧ ∀ j, x.t j → y.t j

def meet (x y : Word U L Rg) : Word U L Rg :=
  ⟨fun d => x.u d ∧ y.u d, fun k v => x.pos k v ∧ y.pos k v,
    fun k v => x.neg k v ∧ y.neg k v, fun j => x.t j ∧ y.t j⟩
def join (x y : Word U L Rg) : Word U L Rg :=
  ⟨fun d => x.u d ∨ y.u d, fun k v => x.pos k v ∨ y.pos k v,
    fun k v => x.neg k v ∨ y.neg k v, fun j => x.t j ∨ y.t j⟩

def anti (z : Vec U L Rg) := ∀ x y, sub x y → sub (z y) (z x)
def constBank {α} (v : Prop) : Bank α := fun _ _ => v
def core (u : U → Prop) : Word U L Rg :=
  ⟨u, constBank True, constBank False, fun j => j = J ∨ j = P⟩
def extract (z : Vec U L Rg) (u : U → Prop) := ¬ (z (core u)).t I
def inc (f : (U → Prop) → Prop) := ∀ u v, (∀ k, u k → v k) → f u → f v

variable (V : (U → Prop) → Bank L → Prop) (F : (U → Prop) → Bank Rg → Prop)
def bottom (x : Word U L Rg) :=
  cover x.pos ∧ (dup x.pos ∨ V x.u x.pos) ∧ (dup x.pos ∨ hasL x.t) ∧ hasR x.t
def topOK (x : Word U L Rg) :=
  ¬dup x.neg ∧ (cover x.neg → ¬ F x.u x.neg) ∧
  shape (left x.t) ∧ (cover x.neg → shape (right x.t))
def pivot (x : Word U L Rg) := bottom V x ∧ topOK F x
def fits (z : Vec U L Rg) := ∀ x, pivot V F x →
  pivot V F (meet x (z x)) ∧ pivot V F (join x (z x))

def separates (f : (U → Prop) → Prop) :=
  (∀ u x, code x → V u x → f u) ∧ (∀ u y, code y → ¬F u y → ¬f u)

def liftL (l : List Role) : Tags
  | I => tip ∈ l | J => mid ∈ l | A => a ∈ l | B => b ∈ l | C => c ∈ l
  | P => True | _ => False
def liftR (l : List Role) : Tags
  | P => tip ∈ l | I => mid ∈ l | R => a ∈ l | W => b ∈ l | T => c ∈ l
  | J => True | _ => False

theorem projection [Nonempty L] [Nonempty Rg] (z : Vec U L Rg)
    (hz : anti z) (ok : fits V F z) :
    inc (extract z) ∧ separates V F (extract z) := by
  refine ⟨?_, ?_, ?_⟩
  · intro u v uv yes off
    exact yes ((hz (core u) (core v)
      ⟨uv, fun _ _ h => h, fun _ _ h => h, fun _ h => h⟩).2.2.2 I off)
  · intro u x good yes
    let f : List Role → Word U L Rg := fun l => ⟨u, x, constBank False, liftL l⟩
    let q := fun l => left (z (f l)).t
    have r : rev q := by
      intro l k lk i
      have h : sub (f l) (f k) := by
        refine ⟨fun _ h => h, fun _ _ h => h, fun _ _ h => h, ?_⟩
        intro j
        cases j <;> first | exact fun h => h | exact lk _
      have back := (hz _ _ h).2.2.2
      cases i <;> exact back _
    have pass : ∀ l, live l → valid q l := by
      intro l shapeL
      have noc : ¬cover (f l).neg := by
        obtain ⟨k⟩ := ‹Nonempty Rg›
        exact fun h => (h k).elim id id
      have w : pivot V F (f l) := by
        refine ⟨⟨good.1, .inr yes, .inr shapeL.2, .inl trivial⟩,
          fun ⟨_, h, _⟩ => h, fun h => (noc h).elim, shapeL.1, fun h => (noc h).elim⟩
      obtain ⟨lower, upper⟩ := ok (f l) w
      have nd : ¬dup (meet (f l) (z (f l))).pos :=
        fun ⟨k, h, g⟩ => good.2 ⟨k, h.1, g.1⟩
      refine ⟨?_, upper.2.2.2.1⟩
      rcases lower.1.2.2.1.resolve_left nd with h | h | h | h
      · exact ⟨mid, h⟩
      · exact ⟨a, h⟩
      · exact ⟨b, h⟩
      · exact ⟨c, h⟩
    have h : sub (f [mid]) (core u) := by
      refine ⟨fun _ h => h, fun _ _ _ => trivial, fun _ _ h => h, ?_⟩
      intro j
      cases j <;> simp [f, liftL, core]
    exact fun no => force q r pass ((hz _ _ h).2.2.2 I no)
  · intro u y good no
    let f : List Role → Word U L Rg := fun l => ⟨u, constBank True, y, liftR l⟩
    let q := fun l => right (z (f l)).t
    have r : rev q := by
      intro l k lk i
      have h : sub (f l) (f k) := by
        refine ⟨fun _ h => h, fun _ _ h => h, fun _ _ h => h, ?_⟩
        intro j
        cases j <;> first | exact fun h => h | exact lk _
      have back := (hz _ _ h).2.2.2
      cases i <;> exact back _
    have pass (l) (sh : shape (fun i => i ∈ l)) (ne : hasR (liftR l)) : valid q l := by
      obtain ⟨k⟩ := ‹Nonempty L›
      have d : dup (f l).pos := ⟨k, trivial, trivial⟩
      have w : pivot V F (f l) := by
        refine ⟨⟨fun _ => .inl trivial, .inl d, .inl d, ne⟩,
          good.2, fun _ => no, ?_, fun _ => sh⟩
        simp [f, shape, left, liftR]
      obtain ⟨lower, upper⟩ := ok (f l) w
      have cov : cover (join (f l) (z (f l))).neg :=
        fun j => (good.1 j).imp Or.inl Or.inl
      refine ⟨?_, upper.2.2.2.2 cov⟩
      rcases lower.1.2.2.2 with h | h | h | h | h
      · exact ⟨tip, h⟩
      · exact ⟨mid, h⟩
      · exact ⟨a, h⟩
      · exact ⟨b, h⟩
      · exact ⟨c, h⟩
    have off := force q r fun l hl => pass l hl.1 (.inr hl.2)
    have col := (pass [tip, mid] (by simp [shape]) (.inl (by simp [liftR]))).1
    obtain ⟨k, mem, keep⟩ := col
    simp only [List.mem_cons, List.not_mem_nil, or_false] at mem
    have h : sub (core u) (f [tip, mid]) := by
      refine ⟨fun _ h => h, fun _ _ h => h, fun _ _ h => False.elim h, ?_⟩
      intro j
      cases j <;> simp [f, liftR, core]
    rcases mem with e | e
    · subst k
      exact (off (r [mid] [tip, mid] (by simp) tip keep)).elim
    · subst k
      exact fun yes => yes ((hz _ _ h).2.2.2 I keep)

#print axioms force
#print axioms projection

-- Lean 4.19 marks grind experimental. It supplies kernel-checked proofs
-- of the finite propositional cases only.
section TagLogic
set_option grind.warning false

-- Positive tag outputs. The flags are a positive-bank double, negative-bank
-- coverage, and the given separator respectively.
def out (d n g : Prop) (t : Tags) : Tags
  | J => d ∨ t A ∨ t B ∨ t C
  | A => d ∨ t B ∨ t I
  | B => d ∨ t J ∨ t C ∨ t I
  | C => d ∨ t J ∨ t A ∨ t I
  | P => n ∧ (t I ∨ t R ∨ t W ∨ t T)
  | R => n ∧ (t P ∨ t W)
  | W => n ∧ (t P ∨ t I ∨ t T)
  | T => n ∧ (t P ∨ t I ∨ t R)
  | I => t A ∨ t B ∨ t C ∨ t R ∨ t W ∨ t T ∨ (t P ∧ g)

def tagsOK (d n : Prop) (s : Tags) :=
  (d ∨ hasL s) ∧ hasR s ∧ shape (left s) ∧ (n → shape (right s))

theorem table (d n g : Prop) (t : Tags) (on : ¬d → g) (off : n → ¬g)
    (good : tagsOK d n t) :
    let z := fun k => ¬ out d n g t k
    (d ∨ hasL (fun k => t k ∧ z k)) ∧ hasR (fun k => t k ∧ z k) ∧
    shape (left (fun k => t k ∨ z k)) ∧ (n → shape (right (fun k => t k ∨ z k))) := by
  simp only [tagsOK, hasL, hasR, shape, left, right, out] at good ⊢
  refine ⟨?_, ?_, ?_, ?_⟩ <;> grind

def solution (g : (U → Prop) → Prop) : Vec U L Rg := fun x =>
  ⟨fun _ => ¬dup x.pos, constBank True, constBank False,
    fun k => ¬ out (dup x.pos) (cover x.neg) (g x.u) x.t k⟩

theorem decreasing (g : (U → Prop) → Prop) (hg : inc g) :
    anti (solution (L := L) (Rg := Rg) g) := by
  intro x y h
  have d : dup x.pos → dup y.pos :=
    fun ⟨i, f, t⟩ => ⟨i, h.2.1 _ _ f, h.2.1 _ _ t⟩
  have n : cover x.neg → cover y.neg :=
    fun hx i => (hx i).imp (h.2.2.1 i false) (h.2.2.1 i true)
  refine ⟨fun _ no yes => no (d yes), fun _ _ _ => trivial, fun _ _ hb => hb, ?_⟩
  have gxy := hg _ _ h.1
  have order := h.2.2.2
  intro k no yes
  apply no
  change out _ _ _ _ k at yes ⊢
  cases k <;> simp only [out] at yes ⊢ <;> grind

theorem shapeDown {x y : Role → Prop} (h : ∀ k, x k → y k) (s : shape y) : shape x := by
  simp only [shape] at *
  grind

end TagLogic

def positive {α} (test : (U → Prop) → Bank α → Prop) :=
  ∀ u x u' x', (∀ d, u d → u' d) → (∀ i v, x i v → x' i v) →
    test u x → test u' x'

theorem bottomUp (hv : positive V) {x y : Word U L Rg} (xy : sub x y)
    (b : bottom V x) : bottom V y := by
  have d : dup x.pos → dup y.pos :=
    fun ⟨i, f, t⟩ => ⟨i, xy.2.1 _ _ f, xy.2.1 _ _ t⟩
  have m := xy.2.2.2
  exact ⟨fun i => (b.1 i).imp (xy.2.1 _ _) (xy.2.1 _ _),
    b.2.1.imp d (hv _ _ _ _ xy.1 xy.2.1),
    b.2.2.1.imp d (Or.imp (m J) (Or.imp (m A) (Or.imp (m B) (m C)))),
    b.2.2.2.imp (m P) (Or.imp (m I) (Or.imp (m R) (Or.imp (m W) (m T))))⟩

theorem topDown (hf : positive F) {x y : Word U L Rg} (xy : sub x y)
    (o : topOK F y) : topOK F x := by
  have n : cover x.neg → cover y.neg :=
    fun hx i => (hx i).imp (xy.2.2.1 _ _) (xy.2.2.1 _ _)
  refine ⟨fun ⟨i, f, t⟩ => o.1 ⟨i, xy.2.2.1 _ _ f, xy.2.2.1 _ _ t⟩,
    fun c h => o.2.1 (n c) (hf _ _ _ _ xy.1 xy.2.2.1 h),
    shapeDown ?_ o.2.2.1, fun c => shapeDown ?_ (o.2.2.2 (n c))⟩ <;>
    intro k <;> cases k <;> exact xy.2.2.2 _

theorem realization (hv : positive V) (hf : positive F) (g : (U → Prop) → Prop)
    (sep : separates V F g) : fits V F (solution g) := by
  classical
  intro x px
  let y := meet x (solution g x)
  let w := join x (solution g x)
  have on : ¬dup x.pos → g x.u :=
    fun h => sep.1 _ _ ⟨px.1.1, h⟩ (px.1.2.1.resolve_left h)
  have off : cover x.neg → ¬g x.u :=
    fun h => sep.2 _ _ ⟨h, px.2.1⟩ (px.2.2.1 h)
  have tags := table (dup x.pos) (cover x.neg) (g x.u) x.t on off
    ⟨px.1.2.2.1, px.1.2.2.2, px.2.2.2.1, px.2.2.2.2⟩
  have bp : y.pos = x.pos := by
    funext i v
    exact propext ⟨And.left, fun h => ⟨h, trivial⟩⟩
  have bn : w.neg = x.neg := by
    funext i v
    exact propext ⟨fun h => h.elim id False.elim, Or.inl⟩
  have bot : bottom V y := by
    unfold bottom
    rw [bp]
    refine ⟨px.1.1, ?_, tags.1, tags.2.1⟩
    by_cases d : dup x.pos
    · exact Or.inl d
    · have yu : y.u = x.u := funext fun i => propext ⟨And.left, fun h => ⟨h, d⟩⟩
      rw [yu]
      exact px.1.2.1
  have top : topOK F w := by
    unfold topOK
    rw [bn]
    refine ⟨px.2.1, ?_, tags.2.2⟩
    intro c
    have d : ¬¬dup x.pos := fun h => off c (on h)
    have wu : w.u = x.u :=
      funext fun i => propext ⟨fun h => h.elim id (fun a => (d a).elim), Or.inl⟩
    rw [wu]
    exact px.2.2.1 c
  have yx : sub y x := ⟨fun _ h => h.1, fun _ _ h => h.1, fun _ _ h => h.1, fun _ h => h.1⟩
  have xw : sub x w :=
    ⟨fun _ h => .inl h, fun _ _ h => .inl h, fun _ _ h => .inl h, fun _ h => .inl h⟩
  exact ⟨⟨bot, topDown _ hf yx px.2⟩, bottomUp _ hv xw px.1, top⟩

theorem equivalence [Nonempty L] [Nonempty Rg] (hv : positive V) (hf : positive F) :
    (∃ z, anti z ∧ fits V F z) ↔ (∃ g, inc g ∧ separates V F g) := by
  constructor
  · rintro ⟨z, az, ok⟩
    exact ⟨_, projection V F z az ok⟩
  · rintro ⟨g, mg, good⟩
    exact ⟨_, decreasing g mg, realization V F hv hf g good⟩

#print axioms table
#print axioms decreasing
#print axioms realization
#print axioms equivalence

/-! Only seven left pairs and eight right pairs are needed. The same nine
    outputs are restricted everywhere, including the common I direction. -/

def pairs : List (Role × Role) :=
  [(a,b), (a,c), (b,c), (mid,a), (mid,b), (mid,c), (tip,a)]
def switch (x q : Role → Prop) (i j : Role) (k : Role) : Prop :=
  if k = i ∨ k = j then q k else x k

def updateL (t : Tags) (r : Role → Prop) : Tags
  | I => r tip | J => r mid | A => r a | B => r b | C => r c
  | k => t k
def updateR (t : Tags) (r : Role → Prop) : Tags
  | P => r tip | I => r mid | R => r a | W => r b | T => r c
  | k => t k

def pairTests (z : Vec U L Rg) := ∀ x, pivot V F x →
  (∀ i j, (i,j) ∈ pairs →
    pivot V F { x with t := updateL x.t (switch (left x.t) (left (z x).t) i j) }) ∧
  (∀ i j, (i,j) ∈ (tip,mid) :: pairs →
    pivot V F { x with t := updateR x.t (switch (right x.t) (right (z x).t) i j) })

def passes (z : List Role → Role → Prop) (l : List Role) (i j : Role) :=
  let r := switch (fun k => k ∈ l) (z l) i j
  (∃ k, r k) ∧ shape r

theorem retained {z : List Role → Role → Prop} (i j : Role)
    (hit : passes z [i,j] i j) : z [i,j] i ∨ z [i,j] j := by
  obtain ⟨k, keep⟩ := hit.1
  by_cases h : k = i ∨ k = j
  · simp only [switch, if_pos h] at keep
    rcases h with eq | eq
    · subst k; exact .inl keep
    · subst k; exact .inr keep
  · simp [switch, h] at keep

theorem forcePairs (z : List Role → Role → Prop) (anti : rev z)
    (pass : ∀ l, live l → ∀ i j, (i,j) ∈ pairs → passes z l i j) : ¬ z [mid] tip := by
  have edge (i j : Role) (ok : live [i,j]) (test : (i,j) ∈ pairs) :
      z [i] j ∨ z [j] i := by
    rcases retained i j (pass [i,j] ok i j test) with h | h
    · exact .inr (anti [j] [i,j] (by simp) i h)
    · exact .inl (anti [i] [i,j] (by simp) j h)
  have notM : ¬z [a] mid := by
    intro m
    have noB := (pass [a] (by simp [live, shape]) mid b (by simp [pairs])).2.2.1
    have noC := (pass [a] (by simp [live, shape]) mid c (by simp [pairs])).2.2.1
    simp [switch, m] at noB noC
    have ba := (edge a b (by simp [live, shape]) (by simp [pairs])).resolve_left noB
    have ca := (edge a c (by simp [live, shape]) (by simp [pairs])).resolve_left noC
    rcases edge b c (by simp [live, shape]) (by simp [pairs]) with bc | cb
    · have bad := (pass [b] (by simp [live, shape]) a c (by simp [pairs])).2.2.2
      simp [switch, ba, bc] at bad
    · have bad := (pass [c] (by simp [live, shape]) a b (by simp [pairs])).2.2.2
      simp [switch, ca, cb] at bad
  have ma := (edge mid a (by simp [live, shape]) (by simp [pairs])).resolve_right notM
  have no := (pass [mid] (by simp [live, shape]) tip a (by simp [pairs])).2.1
  simpa [switch, ma] using no
theorem projectionPairs [Nonempty L] [Nonempty Rg] (z : Vec U L Rg)
    (hz : anti z) (ok : pairTests V F z) :
    inc (extract z) ∧ separates V F (extract z) := by
  refine ⟨?_, ?_, ?_⟩
  · intro u v uv yes off
    exact yes ((hz (core u) (core v)
      ⟨uv, fun _ _ h => h, fun _ _ h => h, fun _ h => h⟩).2.2.2 I off)
  · intro u x good yes
    let f : List Role → Word U L Rg := fun l => ⟨u, x, constBank False, liftL l⟩
    let q := fun l => left (z (f l)).t
    have r : rev q := by
      intro l k lk i
      have h : sub (f l) (f k) := by
        refine ⟨fun _ h => h, fun _ _ h => h, fun _ _ h => h, ?_⟩
        intro j
        cases j <;> first | exact fun h => h | exact lk _
      have back := (hz _ _ h).2.2.2
      cases i <;> exact back _
    have pass : ∀ l, live l → ∀ i j, (i,j) ∈ pairs → passes q l i j := by
      intro l shapeL
      have noc : ¬cover (f l).neg := by
        obtain ⟨k⟩ := ‹Nonempty Rg›
        exact fun h => (h k).elim id id
      have w : pivot V F (f l) := by
        refine ⟨⟨good.1, .inr yes, .inr shapeL.2, .inl trivial⟩,
          fun ⟨_, h, _⟩ => h, fun h => (noc h).elim, shapeL.1, fun h => (noc h).elim⟩
      intro i j test
      have keep := (ok (f l) w).1 i j test
      have al := keep.1.2.2.1.resolve_left good.2
      refine ⟨?_, keep.2.2.2.1⟩
      rcases al with h | h | h | h
      · exact ⟨mid, h⟩
      · exact ⟨a, h⟩
      · exact ⟨b, h⟩
      · exact ⟨c, h⟩
    have h : sub (f [mid]) (core u) := by
      refine ⟨fun _ h => h, fun _ _ _ => trivial, fun _ _ h => h, ?_⟩
      intro j
      cases j <;> simp [f, liftL, core]
    exact fun no => forcePairs q r pass ((hz _ _ h).2.2.2 I no)
  · intro u y good no
    let f : List Role → Word U L Rg := fun l => ⟨u, constBank True, y, liftR l⟩
    let q := fun l => right (z (f l)).t
    have r : rev q := by
      intro l k lk i
      have h : sub (f l) (f k) := by
        refine ⟨fun _ h => h, fun _ _ h => h, fun _ _ h => h, ?_⟩
        intro j
        cases j <;> first | exact fun h => h | exact lk _
      have back := (hz _ _ h).2.2.2
      cases i <;> exact back _
    have pass (l) (sh : shape (fun i => i ∈ l)) (ne : hasR (liftR l))
        (i j : Role) (test : (i,j) ∈ (tip,mid) :: pairs) : passes q l i j := by
      obtain ⟨k⟩ := ‹Nonempty L›
      have d : dup (f l).pos := ⟨k, trivial, trivial⟩
      have w : pivot V F (f l) := by
        refine ⟨⟨fun _ => .inl trivial, .inl d, .inl d, ne⟩,
          good.2, fun _ => no, ?_, fun _ => sh⟩
        simp [f, shape, left, liftR]
      have keep := (ok (f l) w).2 i j test
      refine ⟨?_, keep.2.2.2.2 good.1⟩
      rcases keep.1.2.2.2 with h | h | h | h | h
      · exact ⟨tip, h⟩
      · exact ⟨mid, h⟩
      · exact ⟨a, h⟩
      · exact ⟨b, h⟩
      · exact ⟨c, h⟩
    have off := forcePairs q r fun l hl i j test =>
      pass l hl.1 (.inr hl.2) i j (List.mem_cons_of_mem _ test)
    have col := pass [tip, mid] (by simp [shape]) (.inl (by simp [liftR]))
      tip mid (by simp)
    have keep := (retained tip mid col).resolve_left fun h =>
      off (r [mid] [tip,mid] (by simp) tip h)
    have h : sub (core u) (f [tip, mid]) := by
      refine ⟨fun _ h => h, fun _ _ h => h, fun _ _ h => False.elim h, ?_⟩
      intro j
      cases j <;> simp [f, liftR, core]
    exact fun yes => yes ((hz _ _ h).2.2.2 I keep)

#print axioms forcePairs
#print axioms projectionPairs

end Directions
