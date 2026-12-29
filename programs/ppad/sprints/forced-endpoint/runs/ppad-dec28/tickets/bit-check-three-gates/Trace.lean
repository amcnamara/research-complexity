import Mathlib.Data.Nat.Basic

/- The first-meeting test with three live entries. The graph is the
   circuit after deleting all incoming edges of entry gates. Values
   still come from actual executions, including their enable wires.
   All other entries and all controls are fixed. -/

namespace ThreeGates

structure Point where
  x : Bool
  y : Bool
  k : Bool

/-- A directed path, possibly trivial, restricted to allowed vertices. -/
inductive Path {V : Type} (edge : V → V → Prop) (allow : V → Prop) (a : V) : V → Prop
  | start : allow a → Path edge allow a a
  | step {b c} : Path edge allow a b → edge b c → allow c → Path edge allow a c

structure Network (V : Type) where
  edge : V → V → Prop
  rank : V → ℕ
  order : ∀ u v, edge u v → rank u < rank v
  i : V
  j : V
  k : V
  hi : V
  hj : V
  hk : V
  beforeI : rank hi < rank i
  beforeJ : rank hj < rank j
  beforeK : rank hk < rank k
  val : Point → V → Bool
  signI : Bool → Bool
  signJ : Bool → Bool
  signK : Bool → Bool
  entryI : ∀ p, val p i = (p.x && signI (val p hi))
  entryJ : ∀ p, val p j = (p.y && signJ (val p hj))
  entryK : ∀ p, val p k = (p.k && signK (val p hk))
  -- A changed nonentry has a changed predecessor. This follows locally
  -- from fixed gates and from the three raw bits having no other use.
  back : ∀ p q v, val p v ≠ val q v →
    v = i ∨ v = j ∨ v = k ∨ ∃ u, edge u v ∧ val p u ≠ val q u

namespace Network
variable {V : Type} (D : Network V)

abbrev reaches := Path D.edge (fun _ => True)
abbrev bypass (c : V) := Path D.edge (fun v => v ≠ c)

theorem trace {p q : Point} {allow : V → Prop}
    (ok : ∀ w, D.val p w ≠ D.val q w → allow w) (v : V)
    (diff : D.val p v ≠ D.val q v) :
    ∃ a, (a = D.i ∨ a = D.j ∨ a = D.k) ∧ D.val p a ≠ D.val q a ∧
      D.rank a ≤ D.rank v ∧ Path D.edge allow a v := by
  induction h : D.rank v using Nat.strong_induction_on generalizing v with
  | h n ih =>
    have base (e : v = D.i ∨ v = D.j ∨ v = D.k) :
        ∃ a, (a = D.i ∨ a = D.j ∨ a = D.k) ∧ D.val p a ≠ D.val q a ∧
          D.rank a ≤ n ∧ Path D.edge allow a v :=
      ⟨v, e, diff, Nat.le_of_eq h, .start (ok v diff)⟩
    rcases D.back p q v diff with e | e | e | ⟨w, step, ne⟩
    · exact base (.inl e)
    · exact base (.inr (.inl e))
    · exact base (.inr (.inr e))
    · have lt : D.rank w < n := h ▸ D.order w v step
      obtain ⟨a, src, changed, le, path⟩ := ih _ lt w ne rfl
      exact ⟨a, src, changed, Nat.le_trans le (Nat.le_of_lt lt), .step path step (ok v diff)⟩

theorem fixed {p q : Point} {v : V}
    (i : D.rank D.i ≤ D.rank v → D.reaches D.i v → D.val p D.i = D.val q D.i)
    (j : D.rank D.j ≤ D.rank v → D.reaches D.j v → D.val p D.j = D.val q D.j)
    (k : D.rank D.k ≤ D.rank v → D.reaches D.k v → D.val p D.k = D.val q D.k) :
    D.val p v = D.val q v := by
  by_contra ne
  obtain ⟨a, rfl | rfl | rfl, change, le, path⟩ := D.trace (fun _ _ => trivial) v ne
  · exact change (i le path)
  · exact change (j le path)
  · exact change (k le path)

theorem fixedExcept {p q : Point} {v c : V} (eq : D.val p c = D.val q c)
    (i : D.bypass c D.i v → D.val p D.i = D.val q D.i)
    (j : D.bypass c D.j v → D.val p D.j = D.val q D.j)
    (k : D.rank D.k ≤ D.rank v → D.bypass c D.k v → D.val p D.k = D.val q D.k) :
    D.val p v = D.val q v := by
  by_contra ne
  have ok (w : V) (change : D.val p w ≠ D.val q w) : w ≠ c := by
    rintro rfl
    exact change eq
  obtain ⟨a, rfl | rfl | rfl, change, le, path⟩ := D.trace ok v ne
  · exact change (i path)
  · exact change (j path)
  · exact change (k le path)

/-- The two entries may affect one another in either topological order. -/
theorem pair {p q : Point} (x : p.x = q.x) (y : p.y = q.y)
    (noI : ¬ D.reaches D.k D.hi) (noJ : ¬ D.reaches D.k D.hj) :
    D.val p D.i = D.val q D.i ∧ D.val p D.j = D.val q D.j := by
  have left (early : D.rank D.j < D.rank D.i → D.val p D.j = D.val q D.j) :
      D.val p D.i = D.val q D.i := by
    have eq : D.val p D.hi = D.val q D.hi := D.fixed
      (fun h _ => (Nat.not_le_of_lt D.beforeI h).elim)
      (fun h _ => early (Nat.lt_of_le_of_lt h D.beforeI))
      (fun _ e => (noI e).elim)
    rw [D.entryI, D.entryI, x, eq]
  have right (early : D.rank D.i < D.rank D.j → D.val p D.i = D.val q D.i) :
      D.val p D.j = D.val q D.j := by
    have eq : D.val p D.hj = D.val q D.hj := D.fixed
      (fun h _ => early (Nat.lt_of_le_of_lt h D.beforeJ))
      (fun h _ => (Nat.not_le_of_lt D.beforeJ h).elim)
      (fun _ e => (noJ e).elim)
    rw [D.entryJ, D.entryJ, y, eq]
  have eq := left (fun lt => right (fun gt => (Nat.lt_asymm lt gt).elim))
  exact ⟨eq, right (fun _ => eq)⟩

/-- A projection when the switch is off forces i to pass x for either y. -/
theorem passes (o : V) (off : ∀ x y, D.val ⟨x,y,false⟩ o = x) (y : Bool) :
    D.val ⟨true,y,false⟩ D.i = true := by
  let p : Point := ⟨false,y,false⟩
  let q : Point := ⟨true,y,false⟩
  have hi : D.val p D.i = false := by rw [D.entryI]; rfl
  have hk : D.val p D.k = D.val q D.k := by rw [D.entryK, D.entryK]; rfl
  have diff : D.val p D.i ≠ D.val q D.i := by
    intro e
    have aux : D.val p D.hj = D.val q D.hj := D.fixed
      (fun _ _ => e) (fun h _ => (Nat.not_le_of_lt D.beforeJ h).elim) (fun _ _ => hk)
    have hj : D.val p D.j = D.val q D.j := by
      rw [D.entryJ, D.entryJ, aux]
    have out : D.val p o = D.val q o :=
      D.fixed (fun _ _ => e) (fun _ _ => hj) (fun _ _ => hk)
    exact Bool.false_ne_true ((off false y).symm.trans (out.trans (off true y)))
  change D.val q D.i = true
  cases e : D.val q D.i with
  | false => exact (diff (hi.trans e.symm)).elim
  | true => rfl

theorem binary (a b c : Bool) (h : a ≠ b) (g : a ≠ c) : b = c := by
  cases a <;> cases b <;> cases c <;> first | rfl | exact (h rfl).elim | exact (g rfl).elim

/-- After choosing which branch to project, if the other has no bypass
    to the switch operand, the switch must reach one of the two operands. -/
theorem forcedPath (c o : V)
    (left : ¬ D.bypass c D.i o) (right : ¬ D.bypass c D.j o)
    (outside : ¬ D.reaches D.k c) (noSide : ¬ D.bypass c D.j D.hk)
    (test : ∀ p, D.val p o = (p.x && (!p.k || p.y))) :
    D.reaches D.k D.hi ∨ D.reaches D.k D.hj := by
  by_contra missing
  have ni : ¬ D.reaches D.k D.hi := fun h => missing (.inl h)
  have nj : ¬ D.reaches D.k D.hj := fun h => missing (.inr h)
  have off (x y : Bool) : D.val ⟨x,y,false⟩ o = x := by
    rw [test]
    cases x <;> rfl
  have decode {p q : Point} (e : D.val p c = D.val q c) (f : D.val p D.k = D.val q D.k) :
      D.val p o = D.val q o :=
    D.fixedExcept e (fun h => (left h).elim) (fun h => (right h).elim) (fun _ _ => f)
  have distinct (y : Bool) : D.val ⟨false,false,false⟩ c ≠ D.val ⟨true,y,false⟩ c := by
    intro e
    have z := decode e (by rw [D.entryK, D.entryK]; rfl)
    exact Bool.false_ne_true ((off false false).symm.trans (z.trans (off true y)))
  have same := binary _ _ _ (distinct false) (distinct true)
  have flip (y : Bool) :
      D.val ⟨true,y,true⟩ D.i = true ∧
      D.val ⟨true,y,true⟩ c = D.val ⟨true,y,false⟩ c := by
    obtain ⟨hi, hj⟩ := D.pair (p := ⟨true,y,true⟩) (q := ⟨true,y,false⟩) rfl rfl ni nj
    exact ⟨hi.trans (D.passes o off y),
      D.fixed (fun _ _ => hi) (fun _ _ => hj) (fun _ e => (outside e).elim)⟩
  have eq := (flip false).2.trans (same.trans (flip true).2.symm)
  have hi := (flip false).1.trans (flip true).1.symm
  have hk : D.val ⟨true,false,true⟩ D.hk = D.val ⟨true,true,true⟩ D.hk :=
    D.fixedExcept eq (fun _ => hi) (fun e => (noSide e).elim)
      (fun le _ => (Nat.not_le_of_lt D.beforeK le).elim)
  have out := decode eq (by rw [D.entryK, D.entryK, hk])
  rw [test, test] at out
  exact Bool.false_ne_true out

#print axioms trace
#print axioms pair
#print axioms passes
#print axioms forcedPath

end Network

/-- In the cut graph every entry-reachable node is either live (there
    is a route to the output) or hidden. Each hidden component has at
    most one unmarked supplier. Control-only nodes need no label. -/
structure Marking {V : Type} (edge : V → V → Prop) where
  live : V → Prop
  hidden : V → Prop
  marked : V → Prop
  group : V → V
  apart : ∀ x, live x → ¬ hidden x
  fromLive : ∀ x y, live x → edge x y → live y ∨ hidden y
  trapped : ∀ x y, hidden x → edge x y → hidden y ∧ group x = group y
  unique : ∀ x y u v, live x → live y → ¬ marked x → ¬ marked y →
    edge x u → edge y v → hidden u → hidden v → group u = group v → x = y

/-- A prefix before a stop. Only allowed successors are followed, so the
    prefix may end just before a specified meeting or time. -/
structure Arm {V : Type} {edge : V → V → Prop}
    (M : Marking edge) (allow : V → Prop) (a : V) where
  here : V → Prop
  start : here a
  free : ∀ x, here x → M.live x ∧ ¬ M.marked x
  follow : ∀ x y, here x → edge x y → M.live y → allow y → here y

namespace Arm
variable {V : Type} {edge : V → V → Prop} {M : Marking edge}
    {allow : V → Prop} {a b : V} (A : Arm M allow a)

theorem lastSupplier {v : V} (p : Path edge allow a v) :
    A.here v ∨ (M.hidden v ∧
      ∃ x u, A.here x ∧ edge x u ∧ M.hidden u ∧ M.group u = M.group v) := by
  induction p with
  | start => exact .inl A.start
  | @step w y _ e ok ih =>
    rcases ih with onPath | ⟨hidden, x, u, first, step, inside, same⟩
    · rcases M.fromLive w y (A.free w onPath).1 e with live | hidden
      · exact .inl (A.follow w y onPath e live ok)
      · exact .inr ⟨hidden, w, y, onPath, e, hidden, rfl⟩
    · obtain ⟨hiddenY, group⟩ := M.trapped w y hidden e
      exact .inr ⟨hiddenY, x, u, first, step, inside, same.trans group⟩

theorem blocked {v : V} (live : M.live v) (away : ¬ A.here v) :
    ¬ Path edge allow a v := by
  intro p
  rcases A.lastSupplier p with onPath | ⟨hidden, _⟩
  · exact away onPath
  · exact M.apart v live hidden

/-- Two disjoint unmarked prefixes cannot both reach the same operand
    along allowed paths, even when the paths end outside the live graph. -/
theorem exclusive (B : Arm M allow b) (sep : ∀ v, A.here v → ¬ B.here v)
    {v : V} (pa : Path edge allow a v) (pb : Path edge allow b v) : False := by
  rcases A.lastSupplier pa with ha | ⟨h, x, u, hx, ex, hu, gu⟩ <;>
    rcases B.lastSupplier pb with hb | ⟨k, y, w, hy, ey, hw, gw⟩
  · exact sep v ha hb
  · exact M.apart v (A.free v ha).1 k
  · exact M.apart v (B.free v hb).1 h
  · have eq := M.unique x y u w (A.free x hx).1 (B.free y hy).1
      (A.free x hx).2 (B.free y hy).2 ex ey hu hw (gu.trans gw.symm)
    exact sep y (eq ▸ hx) hy

end Arm

namespace Network
variable {V : Type} (D : Network V)
/-- Two actual control words with the projected position interchanged.
    The physical wiring and the three entry locations are fixed. -/
theorem bothOrders (c o : V) {M : Marking D.edge}
    (A : Arm M (fun v => v ≠ c) D.i) (B : Arm M (fun v => v ≠ c) D.j)
    (sep : ∀ v, A.here v → ¬ B.here v)
    (live : M.live o) (awayA : ¬ A.here o) (awayB : ¬ B.here o)
    (outside : ¬ D.reaches D.k c) (test : ∀ p, D.val p o = (p.x && (!p.k || p.y)))
    (R : Network V) (wiring : R.edge = D.edge)
    (ri : R.i = D.j) (rj : R.j = D.i) (rk : R.k = D.k)
    (si : R.hi = D.hj) (sj : R.hj = D.hi) (sk : R.hk = D.hk)
    (other : ∀ p, R.val p o = (p.x && (!p.k || p.y))) :
    D.reaches D.k D.hi ∨ D.reaches D.k D.hj := by
  have la := A.blocked live awayA
  have lb := B.blocked live awayB
  by_cases side : D.bypass c D.j D.hk
  · have rev := R.forcedPath c o
    simp only [bypass, reaches, wiring, ri, rj, rk, si, sj, sk] at rev
    exact (rev lb la outside (fun p => A.exclusive B sep p side) other).symm
  · exact D.forcedPath c o la lb outside side test

theorem earlier {a h c : V} (path : D.reaches a h) (lt : D.rank h < D.rank c) :
    Path D.edge (fun v => D.rank v < D.rank c) a h := by
  induction path with
  | start => exact .start lt
  | step _ e _ ih => exact .step (ih (Nat.lt_trans (D.order _ _ e) lt)) e lt

/-- The second use of the same marking rule. For a target earlier than c
    it suffices that the outside prefixes are disjoint before c. -/
theorem singlePort {a b h c : V} {M : Marking D.edge}
    (A : Arm M (fun v => D.rank v < D.rank c) a)
    (B : Arm M (fun v => D.rank v < D.rank c) b)
    (sep : ∀ v, A.here v → ¬ B.here v)
    (lt : D.rank h < D.rank c) (pa : D.reaches a h) (pb : D.reaches b h) : False :=
  A.exclusive B sep (D.earlier pa lt) (D.earlier pb lt)

#print axioms Arm.lastSupplier
#print axioms Arm.exclusive
#print axioms bothOrders
#print axioms singlePort

end Network
end ThreeGates
