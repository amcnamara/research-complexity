import Roles
import Switch
import Target

/- A saved view gives the required soundness for every point in its
   accepted set. The printed target can be absent on mixed inputs.
   No common space of labels or endpoint decoder is assumed. -/
namespace Promised.Bridge

abbrev Vertex (J : Type) := J → Bool

structure Row (J : Type) (K : Nat) where
  name : Fin K → J
  gate : (Fin K → Bool) → Bool

structure Network (J : Type) (K : Nat) where
  s : J → Row J K
  p : J → Row J K

variable {J : Type} {K : Nat}

def view (row : Row J K) (x : Vertex J) :=
  (fun a => x (row.name a), row.gate)

def move (rows : J → Row J K) (x : Vertex J) : Vertex J :=
  fun j => (rows j).gate (fun a => x ((rows j).name a))

def good (z : Vertex J) (bit : J) (b : Bool) (net : Network J K) :=
  move net.p z = z ∧ move net.s z ≠ z ∧ move net.p (move net.s z) = z ∧
    ∀ v, Target.answer (move net.s) (move net.p) z v → v bit = b

def witness (bit : J) (net : Network J K) (u v : Vertex J) (j : J) :=
  v bit = true ∧ move net.s u = v ∧ move net.p v = u ∧
    move net.p (move net.s v) j ≠ v j

def same (base net : Network J K) (u v : Vertex J) (j : J) :=
  (∀ i, view (net.s i) u = view (base.s i) u) ∧
  (∀ i, view (net.p i) v = view (base.p i) v) ∧
  net.p j = base.p j ∧
  ∀ a, net.s ((base.p j).name a) = base.s ((base.p j).name a)

theorem move_eq {f g : J → Row J K} {x : Vertex J}
    (h : ∀ i, view (f i) x = view (g i) x) : move f x = move g x := by
  funext i
  let run : (Fin K → Bool) × ((Fin K → Bool) → Bool) → Bool :=
    fun z => z.2 z.1
  exact congrArg run (h i)

theorem keep {base net : Network J K} {bit j : J} {u v : Vertex J}
    (w : witness bit base u v j) (h : same base net u v j) :
    witness bit net u v j := by
  obtain ⟨red, forward, back, fail⟩ := w
  obtain ⟨hs, hp, row, pins⟩ := h
  refine ⟨red, (move_eq hs).trans forward, (move_eq hp).trans back, ?_⟩
  have eq : move net.p (move net.s v) j = move base.p (move base.s v) j := by
    unfold move
    simp only [row, pins]
  exact fun he => fail (eq.symm.trans he)

theorem choose {net : Network J K} {z : Vertex J} {bit : J}
    (all : List (Vertex J)) (nd : all.Nodup) (enum : ∀ v, v ∈ all)
    (g : good z bit true net) :
    ∃ u v j, witness bit net u v j := by
  obtain ⟨h0, step, ok, agree⟩ := g
  obtain ⟨v, ⟨back, fail⟩, red⟩ := (Target.transfer (move net.s) (move net.p)
    all nd enum z h0 step ok (fun v => v bit) true agree).mpr rfl
  have ex : ∃ j, move net.p (move net.s v) j ≠ v j := by
    apply Classical.byContradiction
    intro no
    apply fail
    funext j
    exact Classical.byContradiction fun h => no ⟨j, h⟩
  obtain ⟨j, bad⟩ := ex
  exact ⟨move net.p v, v, j, red, back, rfl, bad⟩

theorem exclude {net : Network J K} {z : Vertex J} {bit j : J} {u v : Vertex J}
    (g : good z bit false net) (w : witness bit net u v j) : False := by
  obtain ⟨_, _, ok, agree⟩ := g
  obtain ⟨red, fwd, back, fail⟩ := w
  have incoming : move net.s (move net.p v) = v := by rw [back, fwd]
  have sink : Target.sink (move net.s) (move net.p) v :=
    ⟨incoming, fun e => fail (congrFun e j)⟩
  have blue := agree v (Target.sink_answer _ _ z ok v sink)
  exact Bool.noConfusion (red.symm.trans blue)

variable {I Cell : Type}
abbrev Grid (I Cell : Type) := I → Cell

/-- Fix the demand vector at its value on the seed. Only the encodings
    of a single red path or a single blue path have obligations. A test
    can be anything on the other points, including constantly true. -/
theorem cover (all : List (Vertex J)) (nd : all.Nodup) (enum : ∀ v, v ∈ all)
    (z : Vertex J) (bit : J) (role : I → Role) (label : I → Cell → Triple)
    (d : I → Pair) (m l r : Grid I Cell → Bool)
    (hm : ∀ x, m x = true ↔ ∀ i, (ask (role i) (label i (x i))).1 = (d i).1)
    (hl : ∀ x, l x = true ↔ ∀ i, role i = false →
      (ask (role i) (label i (x i))).2 = (d i).2)
    (hr : ∀ x, r x = true ↔ ∀ i, role i = true →
      (ask (role i) (label i (x i))).2 = (d i).2)
    (print : Grid I Cell → Option (Network J K))
    (red : ∀ x, Switch.only (m x) (l x) (r x) 4 →
      ∃ net, print x = some net ∧ good z bit true net)
    (blue : ∀ x, Switch.blue (m x) (l x) (r x) →
      ∃ net, print x = some net ∧ good z bit false net)
    (seed : Grid I Cell) (hit : ∀ i, ask (role i) (label i (seed i)) = d i) :
    ∃ base u v j, print seed = some base ∧ witness bit base u v j ∧
      ∀ accept : Grid I Cell → Prop,
        (∀ x net, accept x → Switch.blue (m x) (l x) (r x) →
          print x = some net → same base net u v j) →
        Sound role label d accept := by
  let common (x : Grid I Cell) (i : I) := (ask (role i) (label i (x i))).1 = (d i).1
  let other (x : Grid I Cell) (i : I) := (ask (role i) (label i (x i))).2 = (d i).2
  have passed := Switch.red role (common seed) (other seed) (m seed) (l seed) (r seed)
    (hm seed) (hl seed) (hr seed) (fun i => ⟨congrArg Prod.fst (hit i), congrArg Prod.snd (hit i)⟩)
  obtain ⟨base, encoded, goodRed⟩ := red seed passed
  obtain ⟨u, v, j, w⟩ := choose all nd enum goodRed
  refine ⟨base, u, v, j, encoded, w, ?_⟩
  intro accept views x ax side outside i
  have safe (hx : Switch.blue (m x) (l x) (r x)) : ¬ accept x := by
    intro accepted
    obtain ⟨net, legal, goodBlue⟩ := blue x hx
    exact exclude goodBlue (keep w (views x net accepted hx legal))
  have yes := Switch.one_role role (common x) (other x) (m x) (l x) (r x)
    (hm x) (hl x) (hr x) (accept x) safe ax side
    (fun k diff => ⟨congrArg Prod.fst (outside k diff), congrArg Prod.snd (outside k diff)⟩)
  exact Prod.ext (yes i).1 (yes i).2

#print axioms keep
#print axioms cover
end Promised.Bridge
