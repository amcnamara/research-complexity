import Std.Tactic

/- A promise-level version of the first-NOT argument. No counting or graph
   premise is built into the definition of a wire substitution. -/
namespace SharedRestriction

abbrev Word (I : Type) := I → Bool
abbrev Signal (W : Type) := Word W → Bool

variable {I J W : Type}

def Below (x y : Word I) : Prop := ∀ i, x i = true → y i = true

def Wires (f : Word I → Word J) : Prop :=
  ∀ j, (∃ b, ∀ x, f x j = b) ∨ (∃ i, ∀ x, f x j = x i)

theorem Wires.comp {f : Word I → Word J} {g : Word J → Word W}
    (hg : Wires g) (hf : Wires f) : Wires (g ∘ f) := by
  intro w
  rcases hg w with ⟨b, hb⟩ | ⟨j, hj⟩
  · exact Or.inl ⟨b, fun x => hb (f x)⟩
  · rcases hf j with ⟨b, hb⟩ | ⟨i, hi⟩
    · exact Or.inl ⟨b, fun x => (hj (f x)).trans (hb x)⟩
    · exact Or.inr ⟨i, fun x => (hj (f x)).trans (hi x)⟩

theorem Wires.increasing {f : Word I → Word J} (hf : Wires f)
    {x y} (h : Below x y) : Below (f x) (f y) := by
  intro j hx
  rcases hf j with ⟨b, hb⟩ | ⟨i, hi⟩
  · exact (hb y).trans ((hb x).symm.trans hx)
  · exact (hi y).trans (h i ((hi x).symm.trans hx))

def topWord (I : Type) : Word I := fun _ => true
def botWord (I : Type) : Word I := fun _ => false

structure Pair (I : Type) where
  yes : Word I → Prop
  no : Word I → Prop
  top : yes (topWord I)
  bot : no (botWord I)

def Maps (P : Pair I) (Q : Pair J) (f : Word I → Word J) : Prop :=
  ∀ x, (P.yes x → Q.yes (f x)) ∧ (P.no x → Q.no (f x))

def Correct (P : Pair I) (h : Signal I) : Prop :=
  ∀ x, (P.yes x → h x = true) ∧ (P.no x → h x = false)

abbrev Slots (J I : Type) := J ⊕ (I ⊕ J)

def pack (x : Word J) (z : Word I) (y : Word J) : Word (Slots J I) :=
  Sum.elim x (Sum.elim z y)

def fork (P : Pair I) (T : Pair J) : Pair (Slots J I) where
  yes u := (T.yes (u ∘ Sum.inl) ∧ P.yes (fun i => u (.inr (.inl i)))) ∨
           T.yes (fun i => u (.inr (.inr i)))
  no u := (T.no (u ∘ Sum.inl) ∨ P.no (fun i => u (.inr (.inl i)))) ∧
          T.no (fun i => u (.inr (.inr i)))
  top := Or.inr T.top
  bot := ⟨Or.inl T.bot, T.bot⟩

theorem probeWires (I J : Type) :
    Wires (fun z : Word I => pack (topWord J) z (botWord J)) := by
  rintro (j | i | j)
  · exact Or.inl ⟨true, fun _ => rfl⟩
  · exact Or.inr ⟨i, fun _ => rfl⟩
  · exact Or.inl ⟨false, fun _ => rfl⟩

theorem leftWires (z : Word I) (J : Type) :
    Wires (fun x : Word J => pack x z (botWord J)) := by
  rintro (j | i | j)
  · exact Or.inr ⟨j, fun _ => rfl⟩
  · exact Or.inl ⟨z i, fun _ => rfl⟩
  · exact Or.inl ⟨false, fun _ => rfl⟩

theorem rightWires (z : Word I) (J : Type) :
    Wires (fun y : Word J => pack (topWord J) z y) := by
  rintro (j | i | j)
  · exact Or.inl ⟨true, fun _ => rfl⟩
  · exact Or.inl ⟨z i, fun _ => rfl⟩
  · exact Or.inr ⟨j, fun _ => rfl⟩

theorem step (P : Pair I) (T : Pair J) (g : Signal (Slots J I))
    (mono : ∀ x y, Below x y → g x = true → g y = true)
    (miss : ¬ Correct P (fun z => g (pack (topWord J) z (botWord J)))) :
    ∃ w : Word J → Word (Slots J I), Wires w ∧ Maps T (fork P T) w ∧
      ∃ b, ∀ x, g (w x) = b := by
  classical
  by_cases bad : ∃ z, P.yes z ∧ g (pack (topWord J) z (botWord J)) = false
  · obtain ⟨z, hz, h⟩ := bad
    refine ⟨_, leftWires z J, ?_, false, ?_⟩
    · exact fun _ => ⟨fun p => Or.inl ⟨p, hz⟩, fun n => ⟨Or.inl n, T.bot⟩⟩
    · intro x
      have le : Below (pack x z (botWord J)) (pack (topWord J) z (botWord J)) := by
        rintro (j | i | j) hx
        · rfl
        · exact hx
        · exact hx
      cases e : g (pack x z (botWord J)) with
      | false => rfl
      | true => exact Bool.noConfusion (h.symm.trans (mono _ _ le e))
  · have other : ∃ z, P.no z ∧ g (pack (topWord J) z (botWord J)) = true := by
      apply Classical.byContradiction
      intro no
      apply miss
      intro z
      constructor
      · intro yes
        cases e : g (pack (topWord J) z (botWord J)) with
        | true => exact e
        | false => exact False.elim (bad ⟨z, yes, e⟩)
      · intro n
        cases e : g (pack (topWord J) z (botWord J)) with
        | false => exact e
        | true => exact False.elim (no ⟨z, n, e⟩)
    obtain ⟨z, hz, h⟩ := other
    refine ⟨_, rightWires z J, ?_, true, ?_⟩
    · exact fun _ => ⟨fun p => Or.inr p, fun n => ⟨Or.inr hz, n⟩⟩
    · intro y
      refine mono _ _ ?_ h
      rintro (j | i | j) hx
      · exact hx
      · exact hx
      · exact Bool.noConfusion hx


/-- The two recursive copies have disjoint slots and identical signs. -/
inductive Shape (P : Pair I) : {J : Type} → Pair J → Nat → Prop
  | leaf : Shape P P 0
  | next {J : Type} {T : Pair J} {k : Nat} :
      Shape P T k → Shape P (fork P T) (k + 1)

def Fixed (pre : List (Signal W)) (f : Word J → Word W) : Prop :=
  ∀ g ∈ pre, ∃ b, ∀ x, g (f x) = b

theorem Fixed.comp {pre : List (Signal W)} {f : Word J → Word W}
    (h : Fixed pre f) (w : Word I → Word J) : Fixed pre (f ∘ w) := by
  intro g mem
  obtain ⟨b, eq⟩ := h g mem
  exact ⟨b, fun x => eq (w x)⟩

/-- Signals are the actual inputs to the ordered NOT gates. The first
    remaining signal must increase whenever earlier ones are fixed.
    The second hypothesis is what a cone smaller than M provides:
    no such substitution computes a correct leaf separator. -/
def Ready (P : Pair I) (pre : List (Signal W)) (g : Signal W) : Prop :=
  (∀ {J : Type} (f : Word J → Word W), Wires f → Fixed pre f →
    ∀ x y, Below x y → g (f x) = true → g (f y) = true) ∧
  (∀ f : Word I → Word W, Wires f → Fixed pre f → ¬ Correct P (g ∘ f))

inductive Schedule (P : Pair I) : List (Signal W) → List (Signal W) → Prop
  | nil (pre) : Schedule P pre []
  | cons {pre rest g} : Ready P pre g → Schedule P (g :: pre) rest →
      Schedule P pre (g :: rest)

/-- One common projection preserves the two signs and fixes every signal
    on every leaf input. Earlier frozen signals can include exterior clamps. -/
theorem simultaneous {P : Pair I} {T : Pair J} {H : Pair W} {k : Nat}
    (tree : Shape P T k) {pre rest : List (Signal W)} (order : Schedule P pre rest)
    (length : rest.length ≤ k) (f : Word J → Word W) (wire : Wires f)
    (legal : Maps T H f) (old : Fixed pre f) :
    ∃ p : Word I → Word W, Wires p ∧ Maps P H p ∧ Fixed (pre ++ rest) p := by
  induction tree generalizing pre rest with
  | leaf =>
    cases rest with
    | nil => exact ⟨f, wire, legal, by simpa using old⟩
    | cons => simp at length
  | @next J T k tree ih =>
    cases rest with
    | nil =>
      have choose : Maps T H (f ∘ fun x => pack x (topWord I) (botWord J)) := by
        intro x
        exact ⟨fun a => (legal _).1 (.inl ⟨a, P.top⟩),
               fun b => (legal _).2 ⟨.inl b, T.bot⟩⟩
      exact ih order (Nat.zero_le k) _ (wire.comp (leftWires (topWord I) J)) choose (old.comp _)
    | cons g tail =>
      cases order with
      | cons guard order' =>
        have miss := guard.2 _ (wire.comp (probeWires I J)) (old.comp _)
        obtain ⟨w, hw, ok, b, eq⟩ :=
          step P T (g ∘ f) (guard.1 f wire old) miss
        have legal' : Maps T H (f ∘ w) := by
          intro x
          exact ⟨fun a => (legal _).1 ((ok x).1 a),
                 fun a => (legal _).2 ((ok x).2 a)⟩
        have pre' : Fixed (g :: pre) (f ∘ w) := by
          intro s mem
          rcases List.mem_cons.mp mem with rfl | m
          · exact ⟨b, eq⟩
          · exact old.comp w s m
        obtain ⟨p, hp, hp', fixed⟩ :=
          ih order' (Nat.le_of_succ_le_succ length) _ (wire.comp hw) legal' pre'
        refine ⟨p, hp, hp', ?_⟩
        intro s m
        apply fixed s
        simp only [List.mem_append, List.mem_cons] at m ⊢
        exact m.elim (fun a => Or.inl (Or.inr a))
          (fun h => h.elim (fun a => Or.inl (Or.inl a)) Or.inr)

#print axioms step
#print axioms simultaneous


/-- A raw row/column map generates its two order closures. -/
def closures {R C : Type} [Nonempty R] [Nonempty C]
    (a : R → Word I) (b : C → Word I) : Pair I where
  yes x := ∃ r, Below (a r) x
  no y := ∃ c, Below y (b c)
  top := by
    obtain ⟨r⟩ := (inferInstance : Nonempty R)
    exact ⟨r, fun _ _ => rfl⟩
  bot := by
    obtain ⟨c⟩ := (inferInstance : Nonempty C)
    exact ⟨c, fun _ h => Bool.noConfusion h⟩

/-- Give the indexed locations their leaf bits. Fill the other ones by
    reachability on the positive side. The maps U,V are the host raw words
    computed from a row or a column witness independently. -/
theorem project {R C : Type} [Nonempty R] [Nonempty C]
    (a : R → Word I) (b : C → Word I) (U : R → Word W) (V : C → Word W)
    (location : W → Option I)
    (row : ∀ w i, location w = some i → ∀ r, U r w = true → a r i = true)
    (col : ∀ w i, location w = some i → ∀ c, b c i = true → V c w = true)
    (other : ∀ w, location w = none → ∀ r c, U r w = true → V c w = true) :
    ∃ f, Wires f ∧ Maps (closures a b) (closures U V) f := by
  classical
  let reach (w : W) : Bool := decide (∃ r, U r w = true)
  let f : Word I → Word W := fun x w => (location w).elim (reach w) x
  refine ⟨f, ?_, ?_⟩
  · intro w
    cases h : location w with
    | none => exact Or.inl ⟨reach w, fun _ => by simp [f,h]⟩
    | some i => exact Or.inr ⟨i, fun _ => by simp [f,h]⟩
  · intro x
    constructor
    · rintro ⟨r, hr⟩
      refine ⟨r, ?_⟩
      intro w hw
      cases h : location w with
      | none =>
        have ok : ∃ r, U r w = true := ⟨r, hw⟩
        simp [f, h, reach, ok]
      | some i => simpa [f, h] using hr i (row w i h r hw)
    · rintro ⟨c, hc⟩
      refine ⟨c, ?_⟩
      intro w hw
      cases h : location w with
      | none =>
        have ok : ∃ r, U r w = true := by simpa [f, h, reach] using hw
        obtain ⟨r, hr⟩ := ok
        exact other w h r c hr
      | some i => exact col w i h c (hc i (by simpa [f, h] using hw))

def split (both flag chooseLeft : Bool) : Bool × Bool :=
  (flag && (both || chooseLeft), flag && (both || !chooseLeft))

/-- Alice broadcasts exactly at AND. Bob broadcasts exactly at OR.
    This includes either party inactive and every choice at a fork. -/
theorem gate : ∀ both a b leftA leftB : Bool,
    let u := split both a leftA
    let v := split (!both) b leftB
    ((a && b) = ((u.1 && v.1) ^^ (u.2 && v.2))) ∧
    ((u.1 && v.1) && (u.2 && v.2)) = false := by decide

/-- Masking three data incidences and an unused fourth edge on the control.
    At a designated tuple, d3 is the third data bit or the charge bit. -/
theorem center : ∀ active d1 d2 d3 m1 m2 m3 m4 : Bool,
    let response := ((active && d1) ^^ m1) ^^ ((active && d2) ^^ m2) ^^
                    ((active && d3) ^^ m3) ^^ m4
    (response == (m1 ^^ m2 ^^ m3 ^^ m4)) =
      ((!active) || !(d1 ^^ d2 ^^ d3)) := by decide

#print axioms project
#print axioms gate
#print axioms center

end SharedRestriction

namespace SharedRestriction

/- As in the single-negation sprint's Lift.lean, a bank names available
   wires by their semantics. Each step pays for a gate, including duplicates.
   We retain the ordered list of NOT inputs as well as the binary count. -/

abbrev Bank (I : Type) := Signal I → Prop
variable {I J W : Type}

def base (I : Type) : Bank I := fun g =>
  (∃ b, ∀ x, g x = b) ∨ (∃ i, ∀ x, g x = x i)

def add (S : Bank I) (g : Signal I) : Bank I := fun h => S h ∨ h = g
def binary (isAnd : Bool) (a b : Signal I) : Signal I :=
  fun x => if isAnd then (a x && b x) else (a x || b x)
def negate (g : Signal I) : Signal I := fun x => !(g x)

inductive Built : Bank W → Nat → List (Signal W) → Prop
  | start : Built (base W) 0 []
  | pos {S n gs a b} (op : Bool) : Built S n gs → S a → S b →
      Built (add S (binary op a b)) (n+1) gs
  | neg {S n gs g} : Built S n gs → S g →
      Built (add S (negate g)) n (gs ++ [g])

variable {S : Bank W} {n : Nat} {gs : List (Signal W)}

theorem Built.free (d : Built S n gs) {g : Signal W} (init : base W g) : S g := by
  induction d with
  | start => exact init
  | pos _ _ _ _ ih | neg _ _ ih => exact .inl ih

theorem Built.restrict (d : Built S n gs) {f : Word J → Word W}
    (wf : Wires f) (fix : Fixed gs f) :
    ∃ U : Bank J, Built U n [] ∧ ∀ g, S g → U (g ∘ f) := by
  induction d with
  | start =>
    refine ⟨_, .start, ?_⟩
    rintro g (⟨b, h⟩ | ⟨i, h⟩)
    · exact .inl ⟨b, fun x => h (f x)⟩
    · rcases wf i with ⟨b, hb⟩ | ⟨j, hj⟩
      · exact .inl ⟨b, fun x => (h (f x)).trans (hb x)⟩
      · exact .inr ⟨j, fun x => (h (f x)).trans (hj x)⟩
  | pos op _ a b ih =>
    obtain ⟨U, u, keep⟩ := ih fix
    refine ⟨_, .pos op u (keep _ a) (keep _ b), ?_⟩
    rintro _ (m | rfl)
    · exact .inl (keep _ m)
    · exact .inr rfl
  | @neg B n pre g _ _ ih =>
    obtain ⟨U, u, keep⟩ := ih (fun h m => fix h (List.mem_append_left _ m))
    obtain ⟨b, hb⟩ := fix g (by simp)
    refine ⟨U, u, ?_⟩
    rintro _ (m | rfl)
    · exact keep _ m
    · exact u.free (.inl ⟨!b, fun x => congrArg Bool.not (hb x)⟩)

theorem binaryMono : ∀ (op a b c d : Bool),
    (a = true → c = true) → (b = true → d = true) →
    (if op then a && b else a || b) = true →
    (if op then c && d else c || d) = true := by decide

theorem Built.mono (d : Built S n gs) (zero : gs = []) :
    ∀ g, S g → ∀ x y, Below x y → g x = true → g y = true := by
  induction d with
  | start =>
    rintro g (⟨b, h⟩ | ⟨i, h⟩) x y sub hx
    · exact (h y).trans ((h x).symm.trans hx)
    · exact (h y).trans (sub i ((h x).symm.trans hx))
  | pos op _ ha hb ih =>
    rintro g (m | rfl) x y sub
    · exact ih zero g m x y sub
    · exact binaryMono op _ _ _ _ (ih zero _ ha x y sub) (ih zero _ hb x y sub)
  | neg => simp at zero

def Hard (P : Pair I) (M : Nat) : Prop :=
  ∀ {U : Bank I} {n : Nat}, Built U n [] → n < M → ∀ g, U g → ¬ Correct P g

theorem Schedule.snoc {P : Pair I} {pre tail : List (Signal W)} {g : Signal W}
    (order : Schedule P pre tail) (ready : Ready P (tail.reverse ++ pre) g) :
    Schedule P pre (tail ++ [g]) := by
  induction order with
  | nil => exact .cons (by simpa using ready) (.nil _)
  | cons p _ ih => exact .cons p (ih (by simpa using ready))

theorem Built.ordered {P : Pair I} {M : Nat} (d : Built S n gs)
    (hard : Hard P M) (small : n < M) : Schedule P [] gs := by
  induction d with
  | start => exact .nil _
  | pos _ _ _ _ ih => exact ih (by omega)
  | @neg B n pre g prev hg ih =>
    apply (ih small).snoc
    constructor
    · intro J f wf known
      obtain ⟨U, u, keep⟩ := prev.restrict wf (fun h m => known h (by simpa using m))
      exact u.mono rfl _ (keep g hg)
    · intro f wf known
      obtain ⟨U, u, keep⟩ := prev.restrict wf (fun h m => known h (by simpa using m))
      exact hard u small _ (keep g hg)

/-- Even the binary gate count alone is at least M. NOTs are capped separately. -/
theorem transfer {P : Pair I} {H : Pair W} {T : Pair J} {M k : Nat}
    (hard : Hard P M) (tree : Shape P T k) {f : Word J → Word W}
    (wire : Wires f) (legal : Maps T H f)
    (d : Built S n gs) (budget : gs.length ≤ k) {out : Signal W}
    (mem : S out) (correct : Correct H out) : M ≤ n := by
  apply Nat.le_of_not_lt
  intro small
  obtain ⟨p, hp, mapped, fixed⟩ :=
    simultaneous tree (d.ordered hard small) budget f wire legal (by simp [Fixed])
  obtain ⟨U, u, keep⟩ := d.restrict hp (by simpa using fixed)
  apply hard u small _ (keep out mem)
  intro x
  exact ⟨fun h => (correct _).1 ((mapped x).1 h),
         fun h => (correct _).2 ((mapped x).2 h)⟩

#print axioms Built.restrict
#print axioms Built.ordered
#print axioms transfer

end SharedRestriction

namespace SharedRestriction

variable {I J W : Type}

def Cut (r : Word W → Nat) (i : Nat) : Signal W :=
  fun x => decide (i ≤ r x)

/-- The rank may be coarser than the transcript. At each step we only
    need a different cut to be too cheap to solve the leaf. -/
theorem forceRank {P : Pair I} {T : Pair J} {H : Pair W} {k : Nat}
    (tree : Shape P T k) (r : Word W → Nat)
    (inc : ∀ x y, Below x y → r x ≤ r y)
    (miss : ∀ i (a : Word I → Word W), Wires a → ¬ Correct P (Cut r i ∘ a))
    {f : Word J → Word W} (wire : Wires f) (legal : Maps T H f)
    (lo : Nat) (range : ∀ x, lo ≤ r (f x) ∧ r (f x) < lo + 2^k) :
    ∃ p : Word I → Word W, Wires p ∧ Maps P H p ∧ ∃ c, ∀ x, r (p x) = c := by
  induction tree generalizing lo with
  | leaf =>
    refine ⟨f, wire, legal, lo, ?_⟩
    intro x
    have b := range x
    rw [Nat.pow_zero] at b
    omega
  | @next J T k tree ih =>
    let mid := lo + 2^k
    let g := Cut r mid ∘ f
    have mono : ∀ x y, Below x y → g x = true → g y = true := by
      intro x y xy hx
      exact decide_eq_true (Nat.le_trans (of_decide_eq_true hx) (inc _ _ (wire.increasing xy)))
    obtain ⟨w, hw, ok, b, eq⟩ :=
      step P T g mono (miss mid _ (wire.comp (probeWires I J)))
    have legal' : Maps T H (f ∘ w) := by
      intro x
      exact ⟨fun a => (legal _).1 ((ok x).1 a),
             fun a => (legal _).2 ((ok x).2 a)⟩
    cases b with
    | false =>
      apply ih (wire.comp hw) legal' lo
      intro x
      exact ⟨(range _).1, Nat.lt_of_not_ge (of_decide_eq_false (eq x))⟩
    | true =>
      apply ih (wire.comp hw) legal' mid
      intro x
      refine ⟨of_decide_eq_true (eq x), ?_⟩
      have bound := (range (w x)).2
      rw [Nat.pow_succ] at bound
      change r (f (w x)) < lo + 2^k + 2^k
      omega

/-- A rank need distinguish only strict increases from a legal negative to
    a comparable legal positive. The final leaf cube has legal opposite endpoints. -/
theorem transcript {P : Pair I} {H : Pair W} {p : Word I → Word W}
    (wire : Wires p) (legal : Maps P H p)
    (t r : Word W → Nat) (inc : ∀ x y, Below x y → t x ≤ t y)
    (hits : ∀ y x, H.no y → H.yes x → Below y x → t y < t x → r y < r x)
    (same : ∃ c, ∀ z, r (p z) = c) : ∃ d, ∀ z, t (p z) = d := by
  obtain ⟨c, eq⟩ := same
  refine ⟨t (p (botWord I)), ?_⟩
  intro z
  have low := inc _ _ (wire.increasing (x := botWord I) (y := z)
    (fun _ h => Bool.noConfusion h))
  have high := inc _ _ (wire.increasing (x := z) (y := topWord I) (fun _ _ => rfl))
  have strict := hits _ _ ((legal _).2 P.bot) ((legal _).1 P.top)
    (wire.increasing (fun _ _ => rfl))
  have equal := (eq (botWord I)).trans (eq (topWord I)).symm
  omega

#print axioms forceRank
#print axioms transcript

end SharedRestriction

namespace SharedRestriction

variable {I J W : Type}

/-- A separate positive implementation of each rank threshold suffices.
    The assumed price of each cut is compared with the original total size.
    No sum over thresholds is required. -/
theorem rankedTransfer {P : Pair I} {H : Pair W} {T : Pair J}
    {M k n : Nat} {S : Bank W} {gs : List (Signal W)}
    (hard : Hard P M) (tree : Shape P T k) {f : Word J → Word W}
    (wire : Wires f) (legal : Maps T H f)
    (d : Built S n gs) {out : Signal W} (mem : S out) (correct : Correct H out)
    (t r : Word W → Nat)
    (record : ∀ x y, t x = t y → ∀ g ∈ gs, g x = g y)
    (it : ∀ x y, Below x y → t x ≤ t y)
    (ir : ∀ x y, Below x y → r x ≤ r y)
    (hits : ∀ y x, H.no y → H.yes x → Below y x → t y < t x → r y < r x)
    (bounded : ∀ x, r x < 2^k)
    (price : ∀ i, ∃ U a, Built U a [] ∧ a ≤ n + gs.length ∧ U (Cut r i)) :
    M ≤ n + gs.length := by
  apply Nat.le_of_not_lt
  intro small
  have miss : ∀ i (a : Word I → Word W), Wires a → ¬ Correct P (Cut r i ∘ a) := by
    intro i a wa
    obtain ⟨U, cost, run, le, has⟩ := price i
    obtain ⟨U', run', keep⟩ := run.restrict wa (by simp [Fixed])
    exact hard run' (Nat.lt_of_le_of_lt le small) _ (keep _ has)
  obtain ⟨p, wp, mp, same⟩ :=
    forceRank tree r ir miss wire legal 0
      (fun x => ⟨Nat.zero_le _, by simpa using bounded (f x)⟩)
  obtain ⟨b, hb⟩ := transcript wp mp t r it hits same
  have fixed : Fixed gs p := by
    intro g h
    refine ⟨g (p (botWord I)), ?_⟩
    intro z
    exact record _ _ ((hb z).trans (hb (botWord I)).symm) g h
  obtain ⟨U, u, keep⟩ := d.restrict wp fixed
  apply hard u (by omega) _ (keep out mem)
  intro x
  exact ⟨fun h => (correct _).1 ((mp x).1 h),
         fun h => (correct _).2 ((mp x).2 h)⟩

#print axioms rankedTransfer

end SharedRestriction

namespace SharedRestriction

/-- Remove α from the cut comparisons and clear denominators. Before
    crossing, 16r ≤ v+8r. Beyond half, apply expansion to the complement. -/
theorem noCrossing (v r a : Nat) (before : 16*r ≤ v + 8*r)
    (half : 2*a + r ≤ v) (past : v < 2*(r+a))
    (after : 16*(v-(r+a)) ≤ v + 8*(r+a)) : False := by
  omega

#print axioms noCrossing

end SharedRestriction
