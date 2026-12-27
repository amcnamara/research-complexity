import Loss

/- Compare the three equal corners to the exceptional corner on every
   generated signal still usable by a circuit with at most two savings
   per diagonal. Wires from the core are completely unrestricted. -/
namespace ThreeGates

open LateBlock

variable {α : Type}
abbrev Box (α : Type) := Bool × Bool × α
abbrev W (α : Type) := Wire (Box α)

def z : W α := fun t => t.1
def x : W α := fun t => t.2.1
def atPair (i j : Bool) : α → Box α := fun t => (i, j, t)
def lo (a : W α) := a ∘ atPair false false
def hi (a : W α) := a ∘ atPair true true
def bad (a : W α) := a ∘ atPair true false

inductive Test where
  | zero | one | swap

def other (e : Test) (a : W α) :=
  match e with
  | .zero => lo a
  | .one => hi a
  | .swap => a ∘ atPair false true

def Same (a : W α) (e : Test) : Prop := bad a = other e a
def Flat (a : W α) : Prop := ∀ e, Same a e
def Direct (a : W α) : Prop := a = z ∨ a = x

theorem combine {a b : W α} (o : Op) {e : Test} (u : Same a e) (v : Same b e) :
    Same (gate o a b) e := by
  cases e <;> unfold Same bad at * <;> simp only [other, lo, hi, restrictGate] at * <;>
    rw [u, v]

/-- A single gate with raw pins or selector-independent pins cannot
    isolate the exceptional corner from all three alternatives. -/
theorem single {a b : W α} {o : Op} (u : o = .inv → a = b)
    (ha : Direct a ∨ Flat a) (hb : Direct b ∨ Flat b) :
    ∃ e, Same (gate o a b) e := by
  have hz : Same (z : W α) .one := rfl
  have hx : Same (x : W α) .zero := rfl
  rcases ha with (rfl | rfl) | ha <;> rcases hb with (rfl | rfl) | hb
  · exact ⟨_, combine o hz hz⟩
  · cases o with
    | conj | disj => exact ⟨.swap, rfl⟩
    | inv => rw [u rfl]; exact ⟨_, combine _ hx hx⟩
  · exact ⟨_, combine o hz (hb _)⟩
  · cases o with
    | conj | disj => exact ⟨.swap, rfl⟩
    | inv => rw [u rfl]; exact ⟨_, combine _ hz hz⟩
  · exact ⟨_, combine o hx hx⟩
  · exact ⟨_, combine o hx (hb _)⟩
  · exact ⟨_, combine o (ha _) hz⟩
  · exact ⟨_, combine o (ha _) hx⟩
  · exact ⟨.zero, combine o (ha _) (hb _)⟩

theorem pins {a : W α} (h : Direct a) :
    K (lo a) ∧ K (hi a) ∧ lo a = (fun _ => false) ∧ hi a = (fun _ => true) := by
  rcases h with rfl | rfl <;> exact ⟨⟨_,rfl⟩, ⟨_,rfl⟩, rfl, rfl⟩

theorem forced {a b : W α} {o : Op} (u : o = .inv → a = b)
    (h : Direct a ∨ Direct b) :
    skip (lo a) (lo b) = 1 ∧ skip (hi a) (hi b) = 1 ∧
      (K (lo (gate o a b)) ∨ K (hi (gate o a b))) := by
  have eqL : lo (gate o a b) = gate o (lo a) (lo b) := restrictGate ..
  have eqR : hi (gate o a b) = gate o (hi a) (hi b) := restrictGate ..
  rw [eqL,eqR]
  rcases h with h | h
  · obtain ⟨l,r,leq,req⟩ := pins h
    refine ⟨skipK (.inl l), skipK (.inl r), ?_⟩
    rw [leq,req]
    cases o with
    | conj => exact .inl ⟨false, rfl⟩
    | inv => exact .inl ⟨true, rfl⟩
    | disj => exact .inr ⟨true, rfl⟩
  · obtain ⟨l,r,leq,req⟩ := pins h
    refine ⟨skipK (.inr l), skipK (.inr r), ?_⟩
    cases o with
    | conj => left; rw [leq]; exact ⟨false, by funext t; simp [gate]⟩
    | inv => left; rw [u rfl, leq]; exact ⟨true, rfl⟩
    | disj => right; rw [req]; exact ⟨true, by funext t; simp [gate]⟩

/-- At most two savings on each diagonal are allowed in a putative
    counterexample. A constant on a saturated side cannot be read again. -/
def Usable (l r : Nat) (v : W α) : Prop :=
  (K (lo v) → l < 2) ∧ (K (hi v) → r < 2)

def Policy (l r : Nat) (xs : List (W α)) (e : Test) :=
  ∀ v ∈ xs, Usable l r v → Same v e ∧ (l = 0 ∨ r = 0 → Flat v)

variable {P : Wire α → Prop} {xs : List (W α)} {l r : Nat} {a b : W α} {o : Op}

theorem previous {e} (pol : Policy l r xs e) (has : Has (raw (raw P)) xs a)
    (ok : Usable l r a) (no : ¬ Direct a) :
    Same a e ∧ (l = 0 ∨ r = 0 → Flat a) := by
  rcases has with ⟨_,rfl⟩ | (rfl | ⟨_, (rfl | ⟨_,_,rfl⟩), rfl⟩) | old
  · exact ⟨by cases e <;> rfl, fun _ d => by cases d <;> rfl⟩
  · exact False.elim (no (.inl rfl))
  · exact False.elim (no (.inr rfl))
  · exact ⟨by cases e <;> rfl, fun _ d => by cases d <;> rfl⟩
  · exact pol _ old ok

theorem advance {e} (pol : Policy l r xs e) (ha : Has (raw (raw P)) xs a)
    (hb : Has (raw (raw P)) xs b) (u : o = .inv → a = b)
    (L : l + skip (lo a) (lo b) ≤ 2) (R : r + skip (hi a) (hi b) ≤ 2) :
    ∃ f, Policy (l + skip (lo a) (lo b)) (r + skip (hi a) (hi b)) (gate o a b :: xs) f := by
  have sa : Usable l r a := by
    constructor <;> intro h
    · rw [skipK (.inl h)] at L; omega
    · rw [skipK (.inl h)] at R; omega
  have sb : Usable l r b := by
    constructor <;> intro h
    · rw [skipK (.inr h)] at L; omega
    · rw [skipK (.inr h)] at R; omega
  have keep (f : Test) (allow : f = e ∨ l = 0 ∨ r = 0) :
      Policy (l + skip (lo a) (lo b)) (r + skip (hi a) (hi b)) xs f := by
    intro v hv use
    obtain ⟨h,flat⟩ := pol v hv
      ⟨fun k => by have := use.1 k; omega, fun k => by have := use.2 k; omega⟩
    refine ⟨?_,fun s => flat (by omega)⟩
    rcases allow with rfl | z0
    · exact h
    · exact flat z0 f
  by_cases rawPin : Direct a ∨ Direct b
  · obtain ⟨ls,rs,absorb⟩ := forced u rawPin
    by_cases free : l = 0 ∨ r = 0
    · have either {v : W α} (hv : Has (raw (raw P)) xs v) (sv : Usable l r v) :
          Direct v ∨ Flat v := by
        by_cases direct : Direct v
        · exact .inl direct
        · exact .inr ((previous pol hv sv direct).2 free)
      obtain ⟨f,hf⟩ := single u (either ha sa) (either hb sb)
      refine ⟨f, ?_⟩
      intro v hv use
      rcases List.mem_cons.mp hv with rfl | old
      · exact ⟨hf, fun s => by omega⟩
      · exact keep f (.inr free) v old use
    refine ⟨e, ?_⟩
    intro v hv use
    rcases List.mem_cons.mp hv with rfl | old
    · rcases absorb with h | h
      · have := use.1 h; omega
      · have := use.2 h; omega
    · exact keep e (.inl rfl) v old use
  · obtain ⟨aa,af⟩ := previous pol ha sa (fun h => rawPin (.inl h))
    obtain ⟨bb,bf⟩ := previous pol hb sb (fun h => rawPin (.inr h))
    refine ⟨e, ?_⟩
    intro v hv use
    rcases List.mem_cons.mp hv with rfl | old
    · exact ⟨combine o aa bb, fun s f => combine o (af (by omega) f) (bf (by omega) f)⟩
    · exact keep e (.inl rfl) v old use

theorem diagonals (ok : Trace (raw (raw P)) xs) :
    ∃ ys zs l r, Trace P ys ∧ Trace P zs ∧ ys.length + l = xs.length ∧
      zs.length + r = xs.length ∧
      (∀ v, Has (raw (raw P)) xs v → Has P ys (lo v) ∧ Has P zs (hi v)) ∧
      (l ≤ 2 → r ≤ 2 → ∃ e, Policy l r xs e) := by
  induction ok with
  | nil =>
    refine ⟨[], [], 0, 0, .nil, .nil, rfl, rfl, ?_, ?_⟩
    · intro v hv
      rcases hv with ⟨i,rfl⟩ | (rfl | ⟨_, (rfl | ⟨_,p,rfl⟩), rfl⟩) | h
      · exact ⟨.inl ⟨i,rfl⟩, .inl ⟨i,rfl⟩⟩
      · exact ⟨.inl ⟨false,rfl⟩, .inl ⟨true,rfl⟩⟩
      · exact ⟨.inl ⟨false,rfl⟩, .inl ⟨true,rfl⟩⟩
      · exact ⟨.inr (.inl p), .inr (.inl p)⟩
      · simp at h
    · exact fun _ _ => ⟨.swap, by simp [Policy]⟩
  | @add xs a b o _ ha hb u ih =>
    obtain ⟨ys,zs,l,r,ty,tz,ly,lz,all,pol⟩ := ih
    obtain ⟨al,ar⟩ := all a ha
    obtain ⟨bl,br⟩ := all b hb
    obtain ⟨ys',ty',ol,incL,plen⟩ := extend (o := o) ty al bl (fun h => by rw [u h])
    obtain ⟨zs',tz',orr,incR,qlen⟩ := extend (o := o) tz ar br (fun h => by rw [u h])
    refine ⟨ys',zs',l + skip (lo a) (lo b),r + skip (hi a) (hi b),ty',tz',
      by rw [List.length_cons]; omega, by rw [List.length_cons]; omega, ?_, ?_⟩
    · intro v hv
      by_cases eq : v = gate o a b
      · rw [eq, show lo (gate o a b) = gate o (lo a) (lo b) from restrictGate ..,
          show hi (gate o a b) = gate o (hi a) (hi b) from restrictGate ..]
        exact ⟨ol,orr⟩
      · have old : Has (raw (raw P)) xs v := by simpa [Has, eq] using hv
        obtain ⟨vl,vr⟩ := all v old
        exact ⟨incL _ vl, incR _ vr⟩
    · intro L R
      obtain ⟨e,h⟩ := pol (by omega) (by omega)
      exact advance h ha hb u L R

/-- If three corners are equal to a nonconstant hard core and the
    exception is a mixed corner then three further gates are necessary. -/
theorem guardLoss {f : W α} {g : Wire α} {c n : Nat}
    (hard : Lower P g c) (nc : ¬ K g)
    (left : lo f = g) (right : hi f = g) (off : f ∘ atPair false true = g)
    (diff : bad f ≠ g) (made : Realizes (raw (raw P)) f n) :
    c + 3 ≤ n := by
  obtain ⟨xs,ok,out,rfl⟩ := made
  obtain ⟨ys,zs,l,r,ty,tz,ly,lz,all,pol⟩ := diagonals ok
  obtain ⟨yl,zr⟩ := all f out
  rw [left] at yl
  rw [right] at zr
  have low := hard _ ⟨ys,ty,yl,rfl⟩
  have high := hard _ ⟨zs,tz,zr,rfl⟩
  by_cases enough : c + 3 ≤ xs.length
  · exact enough
  obtain ⟨e,h⟩ := pol (by omega) (by omega)
  have nonL : ¬K (lo f) := by rw [left]; exact nc
  have nonR : ¬K (hi f) := by rw [right]; exact nc
  have use : Usable l r f :=
    ⟨fun k => False.elim (nonL k), fun k => False.elim (nonR k)⟩
  have na : ¬ Direct f := fun d => nonL (pins d).1
  have same := (previous h out use na).1
  apply False.elim
  apply diff
  exact same.trans (by cases e <;> first | exact left | exact right | exact off)

/-- Strip h specified variables, each essential when it is fixed.
    Either assignment is allowed at every stage. -/
def Strip : (h : Nat) → Wire (Dom α h) → Wire α → Prop
  | 0, f, g => f = g
  | h+1, f, g => ∃ i : Bool, f ∘ withBit i ≠ f ∘ withBit (!i) ∧
      Strip h (f ∘ withBit i) g

theorem stripLoss {h n : Nat} {f : Wire (Dom α h)} {g : Wire α} (s : Strip h f g)
    (nc : ¬ K g) (made : Realizes (inputs P h) f n) :
    ∃ m, Realizes P g m ∧ m + h ≤ n := by
  have live : ∀ j, ∀ a : Wire (Dom α j), Strip j a g → ¬ K a := by
    intro j
    induction j with
    | zero => intro a e; change a = g at e; exact e.symm ▸ nc
    | succ j ih =>
      intro a w
      obtain ⟨i,_,t⟩ := w
      rintro ⟨b,rfl⟩
      exact ih _ t ⟨b,rfl⟩
  induction h generalizing n with
  | zero =>
    change f = g at s
    rw [s] at made
    exact ⟨n,made,by omega⟩
  | succ h ih =>
    obtain ⟨i,ne,u⟩ := s
    obtain ⟨m,made',le⟩ := firstLoss (bitSlice (inputs P h) i (!i)) made
      (live h _ u) ne
    obtain ⟨k,hk,bd⟩ := ih u made'
    exact ⟨k,hk,by omega⟩

/-- The t-1 initial restrictions followed by the final mixed corner.
    Variables irrelevant to the current target may be included in P. -/
theorem matched {h n c : Nat} {w : Wire (Dom (Box α) h)} {f : W α} {g : Wire α}
    (hard : Lower P g c) (nc : ¬ K g)
    (s : Strip h w f) (left : lo f = g) (right : hi f = g)
    (off : f ∘ atPair false true = g) (diff : bad f ≠ g)
    (made : Realizes (inputs (raw (raw P)) h) w n) : c + (h+1) + 2 ≤ n := by
  have nf : ¬ K f := by
    rintro ⟨b,rfl⟩
    rw [← left] at nc
    exact nc ⟨b,rfl⟩
  obtain ⟨m,wit,bd⟩ := stripLoss s nf made
  have := guardLoss hard nc left right off diff wit
  omega

/-- With h+1 at least 2k+2, the union contains a forbidden bundle. -/
theorem forbidden {h k n c : Nat} (bundle : 2*k+2 ≤ h+1) (bound : c + (h+1) + 2 ≤ n) :
    c + 2*k + 3 < n := by omega

/-- A defect restores the core after stripping 4k+2 essential inputs. -/
theorem defect {k c n : Nat} {w : Wire (Dom α (4*k+2))} {g : Wire α}
    (pos : 0 < k) (hard : Lower P g c) (nc : ¬K g)
    (s : Strip (4*k+2) w g) (made : Realizes (inputs P (4*k+2)) w n) :
    c + 2*k + 3 < n := by
  obtain ⟨m,wit,bd⟩ := stripLoss s nc made
  have := hard _ wit
  omega

#print axioms single
#print axioms advance
#print axioms diagonals
#print axioms guardLoss
#print axioms stripLoss
#print axioms matched
#print axioms forbidden
#print axioms defect
end ThreeGates
