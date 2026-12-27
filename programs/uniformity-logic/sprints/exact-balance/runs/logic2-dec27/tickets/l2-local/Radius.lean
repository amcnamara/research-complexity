import Std

/- Conditional two-name comparison for radius.md. After truncating isolates
   the partial map covers them and the radius k+1 balls, k = rank - 2.
   Only edges touching radius k (or an isolate) are required to match.
   The first choice has two extra bits. Based on the game conventions of
   logic-synth-degree/TwoNames.lean and logic-path-logdegree/Lift.lean. -/
namespace LocalRadius

structure Graph (A : Type) where
  root : A
  edge : A → A → Prop
  sym : ∀ {x y}, edge x y → edge y x
  ir : ∀ x, ¬edge x x

variable {A B : Type} {k i : Nat}

namespace Graph
variable (G : Graph A)

def live (x : A) := ∃ y, G.edge x y
def near : Nat → A → Prop
  | 0 => fun x => x = G.root
  | j+1 => fun x => near j x ∨ ∃ y, G.edge x y ∧ near j y

def far (j : Nat) (x : A) := G.live x ∧ ¬G.near j x
def sees (j : Nat) (x : A) := ∃ z, G.far j z ∧ G.edge x z
def misses (j : Nat) (x : A) := ∃ z, G.far j z ∧ x ≠ z ∧ ¬G.edge x z

theorem mono {i j : Nat} (le : i ≤ j) {x} (h : G.near i x) : G.near j x := by
  induction le with
  | refl => exact h
  | step _ ih => exact Or.inl ih

theorem apart {x z} (hx : G.far (i+1) x) (hz : G.near i z ∨ ¬ G.live z) :
    x ≠ z ∧ ¬G.edge x z := by
  rcases hz with a|b
  · exact ⟨fun e => hx.2 (Or.inl (e.symm ▸ a)), fun e => hx.2 (Or.inr ⟨z,e,a⟩)⟩
  · exact ⟨fun e => b (e ▸ hx.1), fun e => b ⟨x, G.sym e⟩⟩

end Graph

variable {G : Graph A} {H : Graph B}

structure View (G : Graph A) (H : Graph B) (k : Nat) where
  m : A → B → Prop
  left : ∀ x, G.near (k+1) x ∨ ¬G.live x → ∃ y, m x y
  right : ∀ y, H.near (k+1) y ∨ ¬H.live y → ∃ x, m x y
  layer : ∀ {x y j}, m x y → j ≤ k+1 → (G.near j x ↔ H.near j y)
  status : ∀ {x y}, m x y → (G.live x ↔ H.live y)
  incident : ∀ {x y z w}, m x y → m z w → G.near k z ∨ ¬G.live z →
    (x = z ↔ y = w) ∧ (G.edge x z ↔ H.edge y w)
  reserveG : ∀ j, j < k → ∀ x, G.misses j x
  reserveH : ∀ j, j < k → ∀ y, H.misses j y

namespace View
variable (V : View G H k) {x z : A} {y w : B}

def rev : View H G k where
  m y x := V.m x y
  left := V.right
  right := V.left
  layer h le := (V.layer h le).symm
  status h := (V.status h).symm
  incident a b h :=
    let d := V.incident a b (h.imp (V.layer b (by omega)).mpr (not_congr (V.status b)).mpr)
    ⟨d.1.symm, d.2.symm⟩
  reserveG := V.reserveH
  reserveH := V.reserveG

def link (j : Nat) (x : A) (y : B) :=
  V.m x y ∨ (G.far j x ∧ H.far j y)

def ready (j : Nat) (x : A) (y : B) :=
  V.link j x y ∧ (j = k+1 →
    (G.sees k x ↔ H.sees k y) ∧ (G.misses k x ↔ H.misses k y))

def pair (j : Nat) (x z : A) (y w : B) :=
  V.ready j x y ∧ V.ready j z w ∧ (x = z ↔ y = w) ∧ (G.edge x z ↔ H.edge y w)

theorem reverse (h : V.ready i x y) : V.rev.ready i y x := by
  constructor
  · exact h.1.imp id And.symm
  · exact fun eq => ⟨(h.2 eq).1.symm,(h.2 eq).2.symm⟩

theorem lower (le : i ≤ k) (h : V.ready (i+1) x y) : V.ready i x y := by
  refine ⟨?_,fun eq => by omega⟩
  rcases h.1 with a|⟨⟨l,b⟩,⟨r,c⟩⟩
  · exact Or.inl a
  exact Or.inr ⟨⟨l, fun p => b (Or.inl p)⟩, ⟨r, fun p => c (Or.inl p)⟩⟩

theorem flag (h : V.ready i x y) : x = G.root ↔ y = H.root := by
  rcases h.1 with a|⟨b,c⟩
  · exact V.layer (j:=0) a (by omega)
  exact iff_of_false (fun e => b.2 (G.mono (Nat.zero_le _) e))
    (fun e => c.2 (H.mono (Nat.zero_le _) e))

theorem switch (p : V.pair i x z y w) : V.pair i z x w y :=
  ⟨p.2.1,p.1,⟨fun e => (p.2.2.1.mp e.symm).symm, fun e => (p.2.2.1.mpr e.symm).symm⟩,
    ⟨fun e => H.sym (p.2.2.2.mp (G.sym e)), fun e => G.sym (p.2.2.2.mpr (H.sym e))⟩⟩

theorem edgeReply (le : i ≤ k) (h : V.ready (i+1) x y) (hz : G.far i z)
    (e : G.edge x z) : H.sees i y := by
  by_cases eq : i = k
  · subst i
    exact (h.2 rfl).1.mp ⟨z,hz,e⟩
  by_cases a : G.near (i+1) x
  · have b := h.1.resolve_right (fun f => f.1.2 a)
    have inside : G.near (i+2) z := Or.inr ⟨x,G.sym e,a⟩
    obtain ⟨w,c⟩ := V.left z (Or.inl (G.mono (by omega) inside))
    have d := V.incident c b (Or.inl (G.mono (by omega) a))
    exact ⟨w,⟨(V.status c).mp hz.1, fun p => hz.2 ((V.layer c (by omega)).mpr p)⟩,
      H.sym (d.2.mp (G.sym e))⟩
  have b : H.far (i+1) y := by
    rcases h.1 with c|f
    · exact ⟨(V.status c).mp ⟨z,e⟩, fun p => a ((V.layer c (by omega)).mpr p)⟩
    exact f.2
  obtain ⟨w,f⟩ := b.1
  exact ⟨w,⟨⟨y,H.sym f⟩, fun p => b.2 (Or.inr ⟨w,f,p⟩)⟩, f⟩

theorem move (le : i ≤ k) (h : V.ready (i+1) x y) (z : A) :
    ∃ w, V.pair i x z y w := by
  have h' := V.lower le h
  by_cases same : x = z
  · subst z
    exact ⟨y,h',h',iff_of_true rfl rfl,iff_of_false (G.ir _) (H.ir _)⟩
  by_cases known : G.near i z ∨ ¬G.live z
  · obtain ⟨w,b⟩ := V.left z (known.imp_left (G.mono (by omega)))
    refine ⟨w,h',⟨Or.inl b,fun e => by omega⟩,?_⟩
    rcases h.1 with a|⟨a,c⟩
    · exact V.incident a b (known.imp_left (G.mono le))
    have u := G.apart a known
    have v := H.apart c (known.imp (V.layer b (by omega)).mp (not_congr (V.status b)).mp)
    exact ⟨iff_of_false u.1 v.1, iff_of_false u.2 v.2⟩
  have hz : G.far i z :=
    ⟨Classical.byContradiction (fun bad => known (Or.inr bad)),fun p => known (Or.inl p)⟩
  by_cases e : G.edge x z
  · obtain ⟨w,b,f⟩ := V.edgeReply le h hz e
    have ne : y ≠ w := by
      intro bad
      subst w
      exact H.ir _ f
    exact ⟨w,h',⟨Or.inr ⟨hz,b⟩,fun eq => by omega⟩,iff_of_false same ne,iff_of_true e f⟩
  have u : H.misses i y := by
    rcases Nat.eq_or_lt_of_le le with eq|lt
    · subst i
      exact (h.2 rfl).2.mp ⟨z,hz,same,e⟩
    exact V.reserveH i lt y
  obtain ⟨w,b,ne,f⟩ := u
  exact ⟨w,h',⟨Or.inr ⟨hz,b⟩,fun eq => by omega⟩,iff_of_false same ne,iff_of_false e f⟩

def covers := ∀ x, ∃ y, V.ready (k+1) x y

theorem openMove (c : V.covers) (x : A) : ∃ y, V.pair (k+1) G.root x H.root y := by
  obtain ⟨y,h⟩ := c x
  obtain ⟨w,p⟩ := c G.root
  have eq : w = H.root := (V.flag p).mp rfl
  subst w
  refine ⟨y,p,h,⟨fun e => ((V.flag h).mp e.symm).symm,
    fun e => ((V.flag h).mpr e.symm).symm⟩,?_⟩
  have a : G.near k G.root := G.mono (Nat.zero_le k) (show G.near 0 _ from rfl)
  have b : H.near k H.root := H.mono (Nat.zero_le k) (show H.near 0 _ from rfl)
  have root := p.1.resolve_right (fun f => f.1.2 (Or.inl a))
  rcases h.1 with m|⟨s,t⟩
  · have f := (V.incident m root (Or.inl a)).2
    exact ⟨fun e => H.sym (f.mp (G.sym e)),fun e => G.sym (f.mpr (H.sym e))⟩
  exact iff_of_false (fun e => (G.apart s (Or.inl a)).2 (G.sym e))
    (fun e => (H.apart t (Or.inl b)).2 (H.sym e))

theorem back (p : V.rev.pair i y w x z) : V.pair i x z y w :=
  ⟨V.rev.reverse p.1,V.rev.reverse p.2.1,p.2.2.1.symm,p.2.2.2.symm⟩

end View

inductive Form where
  | flag | eq | adj
  | neg (f : Form)
  | both (f g : Form)
  | swap (f : Form)
  | bind (f : Form)

namespace Form

def rank : Form → Nat
  | flag | eq | adj => 0
  | neg f | swap f => rank f
  | both f g => max (rank f) (rank g)
  | bind f => rank f + 1

def holds (G : Graph A) : Form → A → A → Prop
  | flag, x, _ => x = G.root
  | eq, x, z => x = z
  | adj, x, z => G.edge x z
  | neg f, x, z => ¬holds G f x z
  | both f g, x, z => holds G f x z ∧ holds G g x z
  | swap f, x, z => holds G f z x
  | bind f, x, _ => ∃ z, holds G f x z

variable (V : View G H k)

theorem agree (f : Form) {x z : A} {y w : B} (le : f.rank ≤ i) (cap : i ≤ k+1)
    (h : V.pair i x z y w) : holds G f x z ↔ holds H f y w := by
  induction f generalizing i x z y w with
  | flag => exact V.flag h.1
  | eq => exact h.2.2.1
  | adj => exact h.2.2.2
  | neg f ih => exact not_congr (ih le cap h)
  | both f g ih jh =>
    rw [rank,Nat.max_le] at le
    exact and_congr (ih le.1 cap h) (jh le.2 cap h)
  | swap f ih => exact ih le cap (V.switch h)
  | bind f ih =>
    rw [rank] at le
    cases i with
    | zero => omega
    | succ j =>
      simp only [holds]
      constructor
      · rintro ⟨a,p⟩
        obtain ⟨b,u⟩ := V.move (by omega : j ≤ k) h.1 a
        exact ⟨b,(ih (by omega) (by omega) u).mp p⟩
      · rintro ⟨b,p⟩
        obtain ⟨a,u⟩ := V.rev.move (by omega : j ≤ k) (V.reverse h.1) b
        exact ⟨a,(ih (by omega) (by omega) (V.back u)).mpr p⟩

theorem atRoot (a : V.covers) (b : V.rev.covers) (f : Form) (le : f.rank ≤ k+2) :
    holds G f G.root G.root ↔ holds H f H.root H.root := by
  induction f with
  | flag | eq => exact iff_of_true rfl rfl
  | adj => exact iff_of_false (G.ir _) (H.ir _)
  | neg f ih => exact not_congr (ih le)
  | both f g ih jh =>
    rw [rank,Nat.max_le] at le
    exact and_congr (ih le.1) (jh le.2)
  | swap f ih => exact ih le
  | bind f =>
    rw [rank] at le
    simp only [holds]
    constructor
    · rintro ⟨x,p⟩
      obtain ⟨y,u⟩ := V.openMove a x
      exact ⟨y,(agree V f (by omega) (Nat.le_refl _) u).mp p⟩
    · rintro ⟨y,p⟩
      obtain ⟨x,u⟩ := V.rev.openMove b y
      exact ⟨x,(agree V f (by omega) (Nat.le_refl _) (V.back u)).mpr p⟩

end Form

theorem removeCenters (c d t v : Nat) (hd : d ≤ v) :
    min t (min c (t+v) - d) = min t (c - d) := by omega

theorem threeDegrees {a b c x y z : Nat} (p : a+b = x+y) (q : a+c = x+z)
    (r : b+c = y+z) : a = x ∧ b = y ∧ c = z := by omega

#print axioms View.move
#print axioms Form.atRoot
#print axioms removeCenters
#print axioms threeDegrees
end LocalRadius
