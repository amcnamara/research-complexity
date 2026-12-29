import Std

/- The tag/phase pair template is from bit-optional-statistic/maps.md.
   Here witness cells are unconstrained and the gate cells are simultaneous.
   A block selects witness strings, for example by a physical prefix. -/
namespace PrefixLoss

abbrev Trace (g : Nat) := Fin g → Bool

variable {g : Nat} {W : Type}

structure Rules (W : Type) (g : Nat) where
  step : W → Trace g → Trace g
  out : Fin g
  earlier : ∀ w a b i, (∀ j : Fin g, j.val < i.val → a j = b j) →
    step w a i = step w b i

namespace Rules
variable (R : Rules W g)

def rounds (w : W) : Nat → Trace g → Trace g
  | 0, a => a
  | n+1, a => R.step w (rounds w n a)

theorem settle (w : W) (n : Nat) (a b : Trace g) (i : Fin g) (hi : i.val < n) :
    R.rounds w n a i = R.rounds w n b i := by
  induction n generalizing i with
  | zero => omega
  | succ n ih =>
    apply R.earlier
    intro j hj
    exact ih j (by omega)

def values (w : W) := R.rounds w g (fun _ => false)
def accepts (w : W) := R.values w R.out = true

theorem uniqueTrace (w : W) (a : Trace g) :
    R.step w a = a ↔ a = R.values w := by
  let z : Trace g := fun _ => false
  constructor
  · intro eq
    have frozen : ∀ n, R.rounds w n a = a := by
      intro n
      induction n with
      | zero => rfl
      | succ n ih => simp only [rounds, ih, eq]
    funext i
    exact (congrFun (frozen g).symm i).trans (R.settle w g a z i i.isLt)
  · rintro rfl
    have shift : ∀ n, R.step w (R.rounds w n z) = R.rounds w n (R.step w z) := by
      intro n
      induction n with
      | zero => rfl
      | succ n ih => exact congrArg (R.step w) ih
    funext i
    exact (congrFun (shift g) i).trans (R.settle w g _ z i i.isLt)

structure Payload (W : Type) (g : Nat) where
  word : W
  gates : Trace g
  guard : Bool

def update (y : Payload W g) : Payload W g :=
  ⟨y.word, R.step y.word y.gates, !y.gates R.out && !y.guard⟩

def code (w : W) : Payload W g := ⟨w, R.values w, false⟩

theorem fixed (y : Payload W g) :
    R.update y = y ↔ R.accepts y.word ∧ y = R.code y.word := by
  obtain ⟨w,a,q⟩ := y
  simp only [update, code, Payload.mk.injEq, R.uniqueTrace, accepts]
  by_cases e : a = R.values w
  · subst a
    cases q <;> cases ha : R.values w R.out <;> simp [ha]
  · simp [e]

structure Vertex (W : Type) (g : Nat) where
  colour : Bool
  tag : Bool
  phase : Bool
  data : Payload W g

variable (b : Bool) (z : Payload W g)

def S (u : Vertex W g) : Vertex W g := ⟨b, u.tag, true, R.update u.data⟩
def P (v : Vertex W g) : Vertex W g :=
  ⟨b && v.tag, v.tag, false, if v.tag then v.data else z⟩
def origin : Vertex W g := ⟨false, false, false, z⟩
def point (r : Bool) (w : W) : Vertex W g := ⟨b, true, r, R.code w⟩

theorem source :
    P b z (origin z) = origin z ∧ R.S b (origin z) ≠ origin z ∧
    P b z (R.S b (origin z)) = origin z := by
  cases b <;> simp [P, S, origin]

def endpoint (v : Vertex W g) : Prop :=
  (P b z (R.S b v) = v ∧ R.S b (P b z v) ≠ v) ∨
  (P b z (R.S b v) ≠ v ∧ R.S b (P b z v) = v)

theorem edges (u v : Vertex W g) :
    (R.S b u = v ∧ P b z v = u) ↔
    (u = origin z ∧ v = R.S b (origin z)) ∨
    ∃ w, R.accepts w ∧ u = R.point b false w ∧ v = R.point b true w := by
  constructor
  · rintro ⟨rfl, h⟩
    obtain ⟨c,t,r,y⟩ := u
    cases t
    · left
      have hu : (⟨c,false,r,y⟩ : Vertex W g) = origin z := by
        simpa [S, P, origin, eq_comm] using h
      exact ⟨hu, congrArg (R.S b) hu⟩
    · right
      simp only [S, P, Bool.and_true, if_true, Vertex.mk.injEq] at h
      obtain ⟨rfl, _, rfl, f⟩ := h
      obtain ⟨ok, eq⟩ := (R.fixed y).mp f
      exact ⟨y.word, ok, congrArg (Vertex.mk b true false) eq,
        congrArg (Vertex.mk b true true) (f.trans eq)⟩
  · rintro (⟨rfl, rfl⟩ | ⟨w, ok, rfl, rfl⟩)
    · exact ⟨rfl, (R.source b z).2.2⟩
    · have fix : R.update (R.code w) = R.code w := (R.fixed _).mpr ⟨ok, rfl⟩
      simp [S, P, point, fix]

theorem phaseBlock (r : Bool) (block : W → Prop) :
    (∃ v, v.colour = true ∧ v.tag = true ∧ v.phase = r ∧
      block v.data.word ∧ R.endpoint b z v) ↔
    b = true ∧ ∃ w, R.accepts w ∧ block w := by
  constructor
  · rintro ⟨v, c, t, _, hw, (⟨h,_⟩ | ⟨_,h⟩)⟩
    · rcases (R.edges b z v _).mp ⟨rfl,h⟩ with ⟨e,_⟩ | ⟨w,ok,e,_⟩
      · simp [e, origin] at t
      · subst v
        exact ⟨c,w,ok,hw⟩
    · rcases (R.edges b z _ v).mp ⟨h,rfl⟩ with ⟨_,e⟩ | ⟨w,ok,_,e⟩
      · simp [e, S, origin] at t
      · subst v
        exact ⟨c,w,ok,hw⟩
  · rintro ⟨rfl,w,ok,hw⟩
    have pair := (R.edges true z _ _).mpr (.inr ⟨w,ok,rfl,rfl⟩)
    refine ⟨R.point true r w, rfl, rfl, rfl, hw, ?_⟩
    cases r
    · left
      exact ⟨by rw [pair.1, pair.2], by simp [S, point]⟩
    · right
      exact ⟨by simp [P, point], by rw [pair.2, pair.1]⟩

#print axioms uniqueTrace
#print axioms fixed
#print axioms source
#print axioms edges
#print axioms phaseBlock

end Rules
end PrefixLoss
