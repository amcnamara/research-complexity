import Std

/-!
Adaptive inspection of all solutions of local constraints.
A binary tree has no charge for choosing a question. Its depth is a
bound on the number of inspected coordinates on every path.
-/
namespace Inspect

abbrev Word (V : Type) := V → Bool
abbrev Family (V : Type) := Word V → Prop

variable {V I : Type}

/-- Existence of an inspection tree of depth at most k. -/
inductive Reads : Nat → Family V → Prop where
  | leaf {k P} (unique : ∀ x y, P x → P y → x = y) : Reads k P
  | ask {k P} (v : V) (kids : ∀ bit, Reads k (fun x => P x ∧ x v = bit)) :
      Reads (k+1) P

/-- Scopes may overlap, with no restriction on arity. The closed
neighborhood list of v covers every constraint containing v. -/
structure Local (V I : Type) where
  scope : I → V → Prop
  ok : I → Word V → Prop
  respects : ∀ i x y, (∀ u, scope i u → x u = y u) → ok i x → ok i y
  adj : V → List V
  self : ∀ v, v ∈ adj v
  cliques : ∀ i u v, scope i u → scope i v → v ∈ adj u
  vertices : List V
  total : ∀ v, v ∈ vertices

variable (G : Local V I)

def Local.valid (g : Local V I) (x : Word V) := ∀ i, g.ok i x

/-- Sum of closed degrees on the disagreement set, counting
multiplicity exactly as given by the vertex and neighborhood lists. -/
def dist (b x : Word V) : List V → Nat
  | [] => 0
  | v :: vs => (if x v = b v then 0 else (G.adj v).length) + dist b x vs

def cost (b x : Word V) := dist G b x G.vertices

def agree (F : List V) (x y : Word V) := ∀ v ∈ F, x v = y v

def cell (F : List V) (b x : Word V) := G.valid x ∧ agree F x b

variable [DecidableEq V]

def splice (Q : List V) (a x : Word V) : Word V :=
  fun v => if v ∈ Q then a v else x v

def closed (Q : List V) (b a : Word V) :=
  ∀ u, a u ≠ b u → ∀ v ∈ G.adj u, v ∈ Q

def reached (Q : List V) (b x : Word V) :=
  ∀ u ∈ Q, x u ≠ b u → ∀ v ∈ G.adj u, v ∈ Q

/-- A scope crossing the boundary sees precisely x. -/
theorem validSplice {b a x : Word V} {Q : List V}
    (ha : G.valid a) (hx : G.valid x) (ca : closed G Q b a)
    (cx : reached G Q b x) : G.valid (splice Q a x) := by
  intro i
  by_cases all : ∀ u, G.scope i u → u ∈ Q
  · apply G.respects i a _ _ (ha i)
    intro u hu
    simp [splice, all u hu]
  · apply G.respects i x _ _ (hx i)
    intro u hu
    by_cases mem : u ∈ Q
    · have ea : a u = b u := Classical.byContradiction fun ne =>
        all fun v hv => ca u ne v (G.cliques i u v hu hv)
      have ex : x u = b u := Classical.byContradiction fun ne =>
        all fun v hv => cx u mem ne v (G.cliques i u v hu hv)
      simp [splice, mem, ea, ex]
    · simp [splice, mem]

private theorem compareDist {b a x : Word V} {Q : List V}
    (ca : closed G Q b a) (L : List V) :
    dist G b a L ≤ dist G b (splice Q a x) L ∧
    (∀ u ∈ L, u ∉ Q → x u ≠ b u → dist G b a L < dist G b (splice Q a x) L) := by
  induction L with
  | nil => simp [dist]
  | cons u L ih =>
    have ma : a u ≠ b u → u ∈ Q := fun h => ca u h u (G.self u)
    have h0 : (if a u = b u then 0 else (G.adj u).length) ≤
        (if splice Q a x u = b u then 0 else (G.adj u).length) := by
      by_cases eq : a u = b u
      · simp [eq]
      · simp [splice, ma eq]
    rw [dist, dist]
    refine ⟨Nat.add_le_add h0 ih.1, ?_⟩
    intro v hv out ne
    rcases List.mem_cons.mp hv with rfl | hv
    · have eq := Classical.byContradiction (fun e => out (ma e))
      simp only [splice, if_neg out, if_pos eq, if_neg ne]
      have := List.length_pos_of_mem (G.self v)
      omega
    exact Nat.add_lt_add_of_le_of_lt h0 (ih.2 v hv out ne)

/-- The farthest change a and the closure of discoveries force every
unobserved coordinate to equal the reference b. -/
theorem forced {b a x : Word V} {F Q : List V}
    (ha : cell G F b a) (hx : cell G F b x) (ca : closed G Q b a)
    (cx : reached G Q b x) (first : F ⊆ Q)
    (far : ∀ z, cell G F b z → cost G b z ≤ cost G b a) :
    ∀ v, v ∉ Q → x v = b v := by
  have hz : cell G F b (splice Q a x) :=
    ⟨validSplice G ha.1 hx.1 ca cx, fun v hv => by simp [splice, first hv, ha.2 v hv]⟩
  intro v out
  exact Classical.byContradiction fun ne =>
    Nat.not_lt_of_ge (far _ hz)
      ((compareDist G (x := x) ca G.vertices).2 v (G.total v) out ne)

#print axioms forced

/-- Remaining neighborhood incidences. Repeated neighbors may be overpaid. -/
def left (Q : List V) : List V → Nat
  | [] => 0
  | u :: vs => (if u ∈ Q then 0 else 1) + left Q vs

private theorem leftBound (Q L : List V) : left Q L ≤ L.length := by
  induction L with
  | nil => simp [left]
  | cons u L ih => rw [left, List.length_cons]; split <;> omega

private theorem leftStep {v : V} {Q : List V} (fresh : v ∉ Q) (L : List V) :
    left (v :: Q) L ≤ left Q L ∧ (v ∈ L → left (v :: Q) L < left Q L) := by
  induction L with
  | nil => simp [left]
  | cons u L ih =>
    rw [left, left]
    by_cases eq : u = v
    · subst u
      simp [fresh]
      omega
    · simp only [List.mem_cons, eq, Ne.symm eq, false_or]
      exact ⟨by omega, fun hv => by have := ih.2 hv; omega⟩

def work (Q : List V) (b x : Word V) : List V → Nat
  | [] => 0
  | u :: vs => (if x u = b u then 0 else left Q (G.adj u)) + work Q b x vs

private theorem workBound (Q : List V) (b x : Word V) (L : List V) :
    work G Q b x L ≤ dist G b x L := by
  induction L with
  | nil => simp [work, dist]
  | cons u L ih =>
    rw [work, dist]
    have := leftBound Q (G.adj u)
    split <;> omega

private theorem workStep {v : V} {Q : List V} (fresh : v ∉ Q) (b x : Word V) (L : List V) :
    work G (v :: Q) b x L ≤ work G Q b x L ∧
    (∀ u ∈ L, x u ≠ b u → v ∈ G.adj u → work G (v :: Q) b x L < work G Q b x L) := by
  induction L with
  | nil => simp [work]
  | cons u L ih =>
    rw [work, work]
    have step := leftStep fresh (G.adj u)
    constructor
    · split <;> omega
    intro w hw ne hv
    rcases List.mem_cons.mp hw with e | hw
    · subst w
      rw [if_neg ne, if_neg ne]
      exact Nat.add_lt_add_of_lt_of_le (step.2 hv) ih.1
    have := ih.2 w hw ne hv
    split <;> omega

omit [DecidableEq V] in
/-- A pending question is either in the initial closed neighborhood or
next to a known discrepancy. Consequently it works for every live word. -/
private theorem pending {P : Family V} {Q : List V} {b a : Word V}
    (same : ∀ x y, P x → P y → agree Q x y)
    (openTask : ¬(closed G Q b a ∧ ∀ x, P x → reached G Q b x)) :
    ∃ v, v ∉ Q ∧ ∀ x, P x → ∃ u, (a u ≠ b u ∨ x u ≠ b u) ∧ v ∈ G.adj u := by
  apply Classical.byContradiction
  intro none
  apply openTask
  constructor
  · intro u hu v hv
    exact Classical.byContradiction fun h =>
      none ⟨v, h, fun _ _ => ⟨u, Or.inl hu, hv⟩⟩
  intro x hx u qu hu v hv
  exact Classical.byContradiction fun h =>
    none ⟨v, h, fun y hy =>
      ⟨u, Or.inr (fun eq => hu ((same x y hx hy u qu).trans eq)), hv⟩⟩

private theorem run {F : List V} {b a : Word V}
    (ha : cell G F b a)
    (far : ∀ z, cell G F b z → cost G b z ≤ cost G b a)
    (fuel : Nat) (Q : List V) (P : Family V) (first : F ⊆ Q)
    (live : ∀ x, P x → cell G F b x) (same : ∀ x y, P x → P y → agree Q x y)
    (budget : ∀ x, P x →
      work G Q b a G.vertices + work G Q b x G.vertices ≤ fuel) :
    Reads fuel P := by
  induction fuel generalizing Q P
  all_goals
    by_cases done : closed G Q b a ∧ ∀ x, P x → reached G Q b x
    · apply Reads.leaf
      intro x y hx hy
      have determined := fun z hz => forced G ha (live z hz) done.1 (done.2 z hz) first far
      funext v
      by_cases seen : v ∈ Q
      · exact same x y hx hy v seen
      exact (determined x hx v seen).trans (determined y hy v seen).symm
    obtain ⟨v, fresh, step⟩ := pending G same done
    have dec : ∀ x, P x →
        work G (v :: Q) b a G.vertices + work G (v :: Q) b x G.vertices <
        work G Q b a G.vertices + work G Q b x G.vertices := by
      intro x hx
      obtain ⟨u, Δ, hv⟩ := step x hx
      have da := workStep G fresh b a G.vertices
      have dx := workStep G fresh b x G.vertices
      rcases Δ with ne | ne
      · exact Nat.add_lt_add_of_lt_of_le (da.2 u (G.total u) ne hv) dx.1
      · exact Nat.add_lt_add_of_le_of_lt da.1 (dx.2 u (G.total u) ne hv)
  ·
    exact Reads.leaf fun x _ hx _ => False.elim (Nat.not_lt_zero _ (Nat.lt_of_lt_of_le
      (dec x hx) (budget x hx)))
  · rename_i k ih
    apply Reads.ask v
    intro bit
    apply ih (v :: Q) _ (fun {_} h => List.mem_cons.mpr (.inr (first h)))
      (fun x h => live x h.1)
    · intro x y hx hy u hu
      rcases List.mem_cons.mp hu with rfl | inside
      · exact hx.2.trans hy.2.symm
      exact same x y hx.1 hy.1 u inside
    · intro x hx
      exact Nat.le_of_lt_succ (Nat.lt_of_lt_of_le (dec x hx.1) (budget x hx.1))

omit [DecidableEq V] in
private theorem farthest {X : Type} (A : X → Prop) (f : X → Nat)
    (ex : ∃ x, A x) (r : Nat) (cap : ∀ x, A x → f x ≤ r) :
    ∃ a, A a ∧ ∀ x, A x → f x ≤ f a := by
  induction r with
  | zero =>
    obtain ⟨a, ha⟩ := ex
    exact ⟨a, ha, fun x hx => Nat.le_trans (cap x hx) (Nat.zero_le _)⟩
  | succ r ih =>
    by_cases full : ∃ x, A x ∧ f x = r+1
    · obtain ⟨a, ha, eq⟩ := full
      exact ⟨a, ha, fun x hx => Nat.le_trans (cap x hx) (Nat.le_of_eq eq.symm)⟩
    apply ih
    intro x hx
    have := cap x hx
    have ne : f x ≠ r+1 := fun h => full ⟨x, hx, h⟩
    omega

omit [DecidableEq V] in
private theorem firstQuestions (F : List V) (P : Family V) (k : Nat)
    (after : ∀ A : Family V, (∀ x, A x → P x) →
      (∀ x y, A x → A y → agree F x y) → Reads k A) :
    Reads (k+F.length) P := by
  induction F generalizing P with
  | nil => exact after P (fun _ h => h) (by simp [agree])
  | cons v F ih =>
    apply Reads.ask v
    intro bit
    apply ih
    intro A live same
    apply after A (fun x hx => (live x hx).1)
    intro x y hx hy u hu
    rcases List.mem_cons.mp hu with rfl | h
    · exact (live x hx).2.trans (live y hy).2.symm
    exact same x y hx hy u h

/-- Fixed questions localize every live cell to radius r, followed
by at most 2r adaptive reads. No computational bound on the tree. -/
theorem byDiameter (F : List V) (r : Nat)
    (diam : ∀ b x, G.valid b → G.valid x → agree F x b → cost G b x ≤ r) :
    Reads (2*r+F.length) G.valid := by
  apply firstQuestions
  intro A live same
  by_cases ex : ∃ x, A x
  · obtain ⟨b, hb⟩ := ex
    have someCell : cell G F b b := ⟨live b hb, fun _ _ => rfl⟩
    have cap : ∀ x, cell G F b x → cost G b x ≤ r :=
      fun x hx => diam b x someCell.1 hx.1 hx.2
    obtain ⟨a, ha, far⟩ := farthest (cell G F b) (cost G b) ⟨b, someCell⟩ r cap
    have h : ∀ x, A x → cell G F b x := fun x hx => ⟨live x hx, same x b hx hb⟩
    apply run G ha far _ F _ (fun {_} u => u) h same
    intro x hx
    have aa := Nat.le_trans (workBound G F b a _) (cap _ ha)
    have xx := Nat.le_trans (workBound G F b x _) (cap _ (h x hx))
    omega
  exact Reads.leaf fun x _ hx _ => (ex ⟨x, hx⟩).elim

#print axioms byDiameter

section Sampling

omit [DecidableEq V]

/-- Repeated entries implement integer weights without external libraries. -/
def tickets (vs : List V) : List V :=
  vs.flatMap fun v => List.replicate (G.adj v).length v

private theorem paid (b x : Word V) (L : List V) :
    ((tickets G L).filter fun u => x u == b u).length + dist G b x L =
      (tickets G L).length := by
  induction L with
  | nil => simp [tickets, dist]
  | cons v vs ih =>
    change ((List.replicate (G.adj v).length v ++ tickets G vs).filter
      fun u => x u == b u).length + dist G b x (v :: vs) =
        (List.replicate (G.adj v).length v ++ tickets G vs).length
    rw [List.filter_append, List.length_append, List.length_append, List.filter_replicate,
      List.length_replicate, dist]
    by_cases bit : x v = b v <;> simp [bit] <;> omega

private def batches (F : List V) : Nat → List (List V)
  | 0 => [[]]
  | q+1 => F.flatMap fun v => (batches F q).map (v :: ·)

private theorem productLength {A B C : Type} (X : List A) (Y : List B) (g : A → B → C) :
    (X.flatMap fun x => Y.map (g x)).length = Y.length * X.length := by
  induction X with
  | nil => simp
  | cons x xs ih =>
    rw [List.flatMap_cons, List.length_append, List.length_map, ih,
      List.length_cons, Nat.mul_succ, Nat.add_comm]

private theorem countAll (F : List V) (q : Nat) : (batches F q).length = F.length^q := by
  induction q with
  | zero => rfl
  | succ q ih =>
    rw [batches, productLength F (batches F q) (fun v l => v :: l), ih, Nat.pow_succ]

private theorem countExtend (P : V → Bool) (vs : List V) (L : List (List V)) :
    ((vs.flatMap fun v => L.map (v :: ·)).filter fun l => l.all P).length =
    (L.filter fun l => l.all P).length * (vs.filter P).length := by
  induction vs with
  | nil => simp
  | cons v vs ih =>
    rw [List.flatMap_cons, List.filter_append, List.length_append, ih, List.filter_map,
      List.length_map, List.filter_cons]
    cases e : P v <;> simp [Function.comp_def, e, Nat.mul_succ, Nat.add_comm]

private theorem countGood (P : V → Bool) (F : List V) (q : Nat) :
    ((batches F q).filter fun l => l.all P).length = (F.filter P).length^q := by
  induction q with
  | zero => simp [batches]
  | succ q ih =>
    rw [batches, countExtend, ih, Nat.pow_succ]

private theorem complementary {A : Type} (F : List A) (p : A → Bool) :
    (F.filter p).length + (F.filter fun x => !p x).length = F.length := by
  induction F with
  | nil => rfl
  | cons v vs ih =>
    cases e : p v <;> simp [List.filter, e] <;> omega

private theorem unionBound {A B : Type} (L : List A) (P : List B) (hit : B → A → Bool)
    (cap : Nat) (each : ∀ p ∈ P, (L.filter (hit p)).length ≤ cap)
    (cover : ∀ y ∈ L, ∃ p ∈ P, hit p y = true) : L.length ≤ cap * P.length := by
  induction P generalizing L with
  | nil =>
    cases L with
    | nil => simp
    | cons y ys =>
      obtain ⟨p, hp, _⟩ := cover y (by simp)
      contradiction
  | cons p ps ih =>
    let avoid := fun y => !hit p y
    have rest : (L.filter avoid).length ≤ cap * ps.length := by
      apply ih
      · intro a ha
        have e : (L.filter avoid).filter (hit a) = (L.filter (hit a)).filter avoid := by
          simp only [List.filter_filter]
          apply List.filter_congr
          intro y _
          exact Bool.and_comm _ _
        rw [e]
        exact Nat.le_trans (List.length_filter_le _ _) (each a (by simp [ha]))
      · intro y hy
        obtain ⟨mem, no⟩ := List.mem_filter.mp hy
        obtain ⟨a, ha, yes⟩ := cover y mem
        rcases List.mem_cons.mp ha with eq | h
        · subst a
          simp [avoid, yes] at no
        exact ⟨a, h, yes⟩
    have head := each p (by simp)
    have h : (L.filter (hit p)).length + (L.filter avoid).length = L.length :=
      complementary _ _
    rw [List.length_cons, Nat.mul_succ]
    omega
end Sampling

def volume := (tickets G G.vertices).length

/-- An entirely finite sufficient condition for depth q + 2r.
The list Y covers all valid traces. There is no hypothesis that
unobserved changes have been separated by a previous algorithm. -/
theorem adaptive (Y : List (Word V)) (cover : ∀ x, G.valid x → x ∈ Y) (r q : Nat)
    (small : (volume G - r)^q * (Y.length * Y.length) < (volume G)^q) :
    Reads (2*r+q) G.valid := by
  let F := tickets G G.vertices
  let pairs : List (Word V × Word V) := Y.flatMap fun b => Y.map (Prod.mk b)
  let far := pairs.filter fun p => decide (cost G p.1 p.2 > r)
  let hit := fun (p : Word V × Word V) (l : List V) => l.all (fun v => p.2 v == p.1 v)
  let L := batches F q
  have good : ∃ l ∈ L, ∀ b x, G.valid b → G.valid x → agree l x b → cost G b x ≤ r := by
    apply Classical.byContradiction
    intro none
    have bad : ∀ l ∈ L, ∃ p ∈ far, hit p l = true := by
      intro l hl
      apply Classical.byContradiction
      intro ok
      apply none
      refine ⟨l, hl, ?_⟩
      intro b x hb hx eq
      apply Nat.le_of_not_gt
      intro big
      have mem : (b, x) ∈ pairs :=
        List.mem_flatMap.mpr ⟨b, cover b hb, List.mem_map.mpr ⟨x, cover x hx, rfl⟩⟩
      exact ok ⟨(b,x), List.mem_filter.mpr ⟨mem, decide_eq_true big⟩,
        List.all_eq_true.mpr (fun v hv => by simp [eq v hv])⟩
    have each : ∀ p ∈ far, (L.filter (hit p)).length ≤ (volume G - r)^q := by
      intro p hp
      have h : cost G p.1 p.2 > r := of_decide_eq_true (List.mem_filter.mp hp).2
      change ((batches F q).filter fun l => l.all (fun v => p.2 v == p.1 v)).length ≤ _
      rw [countGood]
      apply Nat.pow_le_pow_left
      have hh : (F.filter fun v => p.2 v == p.1 v).length + cost G p.1 p.2 = volume G :=
        paid _ _ _ _
      omega
    have h := unionBound L far hit _ each bad
    have size : far.length ≤ Y.length * Y.length :=
      Nat.le_trans (List.length_filter_le _ _) (Nat.le_of_eq (productLength Y Y Prod.mk))
    have e : L.length = (volume G)^q := countAll F q
    exact Nat.not_le_of_lt small (e ▸ Nat.le_trans h (Nat.mul_le_mul_left _ size))
  obtain ⟨l, hl, diam⟩ := good
  have len : ∀ A : List V, ∀ k, l ∈ batches A k → l.length = k := by
    intro A k
    clear hl diam
    induction k generalizing l with
    | zero => simp [batches]
    | succ k ih =>
      intro mem
      obtain ⟨u, _, hm⟩ := List.mem_flatMap.mp mem
      obtain ⟨vs, hvs, eq⟩ := List.mem_map.mp hm
      subst l
      exact congrArg Nat.succ (ih vs hvs)
  have result := byDiameter G l r diam
  rw [len F q hl] at result
  exact result

#print axioms adaptive

section IntegerBound
omit [DecidableEq V]

private theorem bernoulli (a t m : Nat) :
    a^m * ((a+t)+m*t) ≤ (a+t)^m * (a+t) := by
  induction m with
  | zero => simp
  | succ m ih =>
    have step : a * ((a+t)+(m+1)*t) ≤ (a+t) * ((a+t)+m*t) := by
      rw [Nat.succ_mul, ← Nat.add_assoc, Nat.mul_add, Nat.add_mul a t]
      exact Nat.add_le_add_left (by rw [Nat.mul_comm a t]; exact Nat.mul_le_mul_left _ (by omega)) _
    rw [Nat.pow_succ, Nat.pow_succ, Nat.mul_assoc]
    apply Nat.le_trans (Nat.mul_le_mul_left _ step)
    rw [Nat.mul_left_comm (a^m) (a+t), Nat.mul_comm ((a+t)^m) (a+t), Nat.mul_assoc (a+t)]
    exact Nat.mul_le_mul_left _ ih

private theorem half {W r m : Nat} (hw : 0 < W) (h : W ≤ m*r) :
    2*(W-r)^m ≤ W^m := by
  by_cases hr : r ≤ W
  · have b := bernoulli (W-r) r m
    rw [Nat.sub_add_cancel hr] at b
    apply Nat.le_of_mul_le_mul_right _ hw
    rw [Nat.mul_comm 2, Nat.mul_assoc, Nat.two_mul]
    exact Nat.le_trans (Nat.mul_le_mul_left _ (by omega : W+W ≤ W+m*r)) b
  have hm : m ≠ 0 := by intro e; rw [e, Nat.zero_mul] at h; omega
  simp [show W-r = 0 by omega, Nat.zero_pow (show 0 < m by omega)]

private theorem enough {W r m M B : Nat} (hw : 0 < W) (h : W ≤ m*r) (catalog : M ≤ 2^B) :
    (W-r)^(m*(B+B+1)) * (M*M) < W^(m*(B+B+1)) := by
  have cub := Nat.pow_le_pow_left (half hw h) (B+B+1)
  rw [Nat.mul_pow, ← Nat.pow_mul, ← Nat.pow_mul, Nat.pow_succ 2, Nat.pow_add] at cub
  have twice := Nat.mul_le_mul_left ((W-r)^(m*(B+B+1))) (Nat.mul_le_mul catalog catalog)
  have le : 2*((W-r)^(m*(B+B+1)) * (M*M)) ≤ W^(m*(B+B+1)) := by
    apply Nat.le_trans (Nat.mul_le_mul_left 2 twice)
    exact Nat.le_trans (Nat.le_of_eq (by ac_rfl)) cub
  have pos : 0 < W^(m*(B+B+1)) := Nat.pow_pos hw
  omega
end IntegerBound

/-- For M ≤ 2^B and W ≤ m²B, depth (4B+1)m suffices. -/
theorem integerDepth (Y : List (Word V)) (cover : ∀ x, G.valid x → x ∈ Y)
    {B m : Nat} (nz : 0 < volume G) (catalog : Y.length ≤ 2^B)
    (size : volume G ≤ m*(m*B)) :
    Reads ((4*B+1)*m) G.valid := by
  have tree := adaptive G Y cover (m*B) (m*(B+B+1)) (enough nz size catalog)
  rw [show 2*(m*B)+m*(B+B+1) = (4*B+1)*m by
    rw [Nat.mul_add, Nat.mul_add, Nat.mul_one, Nat.add_mul, Nat.one_mul,
        Nat.mul_assoc 4, Nat.mul_comm B m]
    omega] at tree
  exact tree

#print axioms integerDepth
end Inspect
