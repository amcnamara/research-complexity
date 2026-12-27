import Std.Tactic

/-!
Short paths on clique inputs. This is the avoidance proof, with recursive
midpoint languages rather than a particular encoding of machine states.
A tuple is represented by its list of selected vertices, including part tags.
All edge names in the application are in a fixed order.
-/
namespace Short

abbrev Bag := List Nat
abbrev Family := List Bag

inductive Test where
  | free
  | yes (a b : Nat)
  | no (a b : Nat)
  deriving DecidableEq

abbrev Path := List Test
abbrev Lang := Path → Prop

def endpoints : Test → Bag
  | .free => []
  | .yes a b | .no a b => [a, b]

def hits : Test → Bag
  | .free | .no _ _ => []
  | .yes a b => [a, b]

def seen (p : Path) : Bag := p.flatMap endpoints
def used (p : Path) : Bag := p.flatMap hits

def passes (x : Bag) : Test → Prop
  | .free => True
  | .yes a b => a ≠ b ∧ a ∈ x ∧ b ∈ x
  | .no a b => ¬ (a ∈ x ∧ b ∈ x)

def accepts (R : Lang) (x : Bag) : Prop :=
  ∃ p, R p ∧ ∀ e ∈ p, passes x e

/-- Unroll a length 2^d interval by the choice of its middle node.
    The leaves allow arbitrarily many alternatives, each of one test. -/
def shape (W : Nat) : Nat → Lang → Prop
  | 0, R => ∀ p, R p → p.length = 1
  | d+1, R => ∃ L U : Nat → Lang,
      (∀ i, i < W → shape W d (L i) ∧ shape W d (U i)) ∧
      ∀ p, R p ↔ ∃ i, i < W ∧ ∃ l r, L i l ∧ U i r ∧ p = l ++ r

def idx : Bag → Nat → Nat
  | [], _ => 0
  | x :: xs, v => if v = x then xs.length else idx xs v

theorem idxSmall {I : Bag} {v : Nat} (h : v ∈ I) : idx I v < I.length := by
  induction I with
  | nil => simp at h
  | cons x xs ih =>
    by_cases eq : v = x
    · simp [idx, eq]
    · rw [idx, if_neg eq, List.length_cons]
      exact Nat.lt_succ_of_lt (ih ((List.mem_cons.mp h).resolve_left eq))

theorem idxDiff {I : Bag} {a b : Nat} (ha : a ∈ I) (hb : b ∈ I) (ab : a ≠ b) :
    idx I a ≠ idx I b := by
  induction I with
  | nil => simp at ha
  | cons x xs ih =>
    rw [idx, idx]
    by_cases aeq : a = x
    · have neq : b ≠ x := fun h => ab (aeq.trans h.symm)
      rw [if_pos aeq, if_neg neq]
      exact Ne.symm (Nat.ne_of_lt (idxSmall ((List.mem_cons.mp hb).resolve_left neq)))
    · have av := (List.mem_cons.mp ha).resolve_left aeq
      rw [if_neg aeq]
      by_cases beq : b = x
      · rw [if_pos beq]
        exact Nat.ne_of_lt (idxSmall av)
      · rw [if_neg beq]
        exact ih av ((List.mem_cons.mp hb).resolve_left beq)

structure Ext (I J : Bag) : Prop where
  sub : I ⊆ J
  same : ∀ v ∈ I, idx J v = idx I v

theorem Ext.refl (I : Bag) : Ext I I := ⟨fun _ h => h, fun _ _ => rfl⟩

theorem Ext.trans {I J K : Bag} (a : Ext I J) (b : Ext J K) : Ext I K :=
  ⟨fun _ h => b.sub (a.sub h), fun v hv => (b.same v (a.sub hv)).trans (a.same v hv)⟩

theorem longer {I : Bag} {v : Nat} (h : v ∉ I) : Ext I (v :: I) := by
  refine ⟨fun _ hv => List.mem_cons_of_mem _ hv, ?_⟩
  intro w hw
  have ne : w ≠ v := fun e => h (e ▸ hw)
  simp [idx, ne]

theorem place (I : Bag) (v : Nat) :
    ∃ J, Ext I J ∧ v ∈ J ∧ J.length ≤ I.length + 1 := by
  by_cases h : v ∈ I
  · exact ⟨I, .refl I, h, Nat.le_succ _⟩
  · exact ⟨v :: I, longer h, List.mem_cons_self, Nat.le_refl _⟩

def cross (I : Bag) (p q : Path) : Prop :=
  ∀ v ∈ used p, v ∈ seen q → v ∈ I

structure Good (K : Nat) (F : Family) (I : Bag) (p : Path) : Prop where
  src : ∀ v ∈ used p, ∃ x ∈ F, v ∈ x
  consistent : ∀ a b, Test.yes a b ∈ p → Test.no a b ∉ p
  live : ∀ a b, Test.no a b ∈ p → ¬ (a ∈ I ∧ b ∈ I)
  colored : ∃ f : Nat → Nat, (∀ v ∈ I, f v = idx I v) ∧
    ∀ a b, Test.yes a b ∈ p → f a < K ∧ f b < K ∧ f a ≠ f b

theorem leaf {K : Nat} {F : Family} {x I : Bag} {e : Test}
    (space : I.length + 2 ≤ K) (hx : x ∈ F) (hi : I ⊆ x) (ok : passes x e) :
    Good K F I [e] := by
  cases e with
  | free =>
    exact ⟨by simp [used, hits], by simp, by simp, idx I, fun _ _ => rfl, by simp⟩
  | no a b =>
    refine ⟨by simp [used, hits], by simp, ?_, idx I, fun _ _ => rfl, by simp⟩
    simp only [passes] at ok
    intro u v he h
    simp only [List.mem_singleton, Test.no.injEq] at he
    rcases he with ⟨rfl, rfl⟩
    exact ok ⟨hi h.1, hi h.2⟩
  | yes a b =>
    simp only [passes] at ok
    obtain ⟨J, ej, ha, sj⟩ := place I a
    obtain ⟨J', ej', hb, sj'⟩ := place J b
    refine ⟨?_, by simp, by simp, idx J', (ej.trans ej').same, ?_⟩
    · intro v hv
      refine ⟨x, hx, ?_⟩
      simp [used, hits] at hv
      rcases hv with rfl | rfl
      · exact ok.2.1
      · exact ok.2.2
    · intro u v h
      simp only [List.mem_singleton, Test.yes.injEq] at h
      rcases h with ⟨rfl, rfl⟩
      have sl : J'.length ≤ K := by omega
      exact ⟨Nat.lt_of_lt_of_le (idxSmall (ej'.sub ha)) sl,
        Nat.lt_of_lt_of_le (idxSmall hb) sl, idxDiff (ej'.sub ha) hb ok.1⟩

theorem endsYes {p : Path} {a b : Nat} (h : Test.yes a b ∈ p) :
    a ∈ used p ∧ b ∈ used p := by
  exact ⟨List.mem_flatMap.mpr ⟨_, h, by simp [hits]⟩,
    List.mem_flatMap.mpr ⟨_, h, by simp [hits]⟩⟩

theorem endsNo {p : Path} {a b : Nat} (h : Test.no a b ∈ p) :
    a ∈ seen p ∧ b ∈ seen p := by
  exact ⟨List.mem_flatMap.mpr ⟨_, h, by simp [endpoints]⟩,
    List.mem_flatMap.mpr ⟨_, h, by simp [endpoints]⟩⟩

theorem usedSeen {p : Path} {v : Nat} (h : v ∈ used p) : v ∈ seen p := by
  obtain ⟨e, he, hv⟩ := List.mem_flatMap.mp h
  refine List.mem_flatMap.mpr ⟨_, he, ?_⟩
  cases e <;> simp_all [hits, endpoints]

theorem footprint (p : Path) : (seen p).length ≤ 2 * p.length := by
  induction p with
  | nil => simp [seen]
  | cons e p ih =>
    have : (endpoints e).length ≤ 2 := by cases e <;> simp [endpoints]
    simp only [seen, List.flatMap_cons, List.length_append, List.length_cons] at *
    omega

theorem combine {K : Nat} {F : Family} {I J : Bag} {p q : Path}
    (ext : Ext I J) (l : Good K F J p) (r : Good K F J q)
    (lr : cross J p q) (rl : cross J q p) : Good K F I (p ++ q) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro v h
    simp only [used, List.flatMap_append, List.mem_append] at h
    exact h.elim (l.src v) (r.src v)
  · intro a b hy hn
    rcases List.mem_append.mp hy with y | y <;> rcases List.mem_append.mp hn with n | n
    · exact l.consistent _ _ y n
    · have yy := endsYes y
      have nn := endsNo n
      exact r.live _ _ n ⟨lr _ yy.1 nn.1, lr _ yy.2 nn.2⟩
    · have yy := endsYes y
      have nn := endsNo n
      exact l.live _ _ n ⟨rl _ yy.1 nn.1, rl _ yy.2 nn.2⟩
    · exact r.consistent _ _ y n
  · intro a b h bad
    have hj := And.intro (ext.sub bad.1) (ext.sub bad.2)
    exact (List.mem_append.mp h).elim (fun e => l.live a b e hj) (fun e => r.live a b e hj)
  · obtain ⟨f, fJ, fc⟩ := l.colored
    obtain ⟨g, gJ, gc⟩ := r.colored
    let z := fun v => if v ∈ used p then f v else g v
    have agree : ∀ v ∈ used q, z v = g v := by
      intro v hv
      dsimp [z]
      split
      · rename_i hu
        have hmem := lr v hu (usedSeen hv)
        exact (fJ v hmem).trans (gJ v hmem).symm
      · rfl
    refine ⟨z, ?_, ?_⟩
    · intro v hv
      dsimp [z]
      split
      · exact (fJ v (ext.sub hv)).trans (ext.same v hv)
      · exact (gJ v (ext.sub hv)).trans (ext.same v hv)
    · intro a b h
      rcases List.mem_append.mp h with h | h
      · obtain ⟨ha, hb⟩ := endsYes h
        simpa only [z, if_pos ha, if_pos hb] using fc a b h
      · obtain ⟨ha, hb⟩ := endsYes h
        rw [agree a ha, agree b hb]
        exact gc a b h

def avoids (I E : Bag) (p : Path) : Prop :=
  ∀ v ∈ used p, v ∈ E → v ∈ I

def load (E xs : Bag) := xs.countP (fun x => decide (x ∈ E))

theorem increase (E J xs : Bag) {v : Nat} (fresh : v ∉ E) (new : v ∈ J) (hv : v ∈ xs) :
    load E xs + 1 ≤ load (J ++ E) xs := by
  induction xs with
  | nil => simp at hv
  | cons x xs ih =>
    rw [load, load, List.countP_cons, List.countP_cons]
    by_cases eq : v = x
    · subst x
      have hh : load E xs ≤ load (J ++ E) xs := by
        apply List.countP_mono_left
        intro y _ h
        simp only [decide_eq_true_eq, List.mem_append] at *
        exact Or.inr h
      unfold load at hh
      simp only [decide_eq_true_eq, if_neg fresh, if_pos (List.mem_append.mpr (Or.inl new)
        : v ∈ J ++ E)]
      omega
    · have hh := ih ((List.mem_cons.mp hv).resolve_left eq)
      unfold load at hh
      by_cases h : x ∈ E
      · simp only [decide_eq_true_eq, if_pos h, if_pos (List.mem_append.mpr (Or.inr h)
          : x ∈ J ++ E)]
        omega
      · simp only [decide_eq_true_eq, if_neg h]
        split <;> omega

/-- Two independent services for finding paths that avoid prescribed
    vertices positively can be joined. Negative tests may be arbitrary. -/
theorem pair {m : Nat} {I : Bag} {A R : Lang}
    (left : ∀ E : Bag, E.length ≤ (m+1)*m →
      ∃ p, A p ∧ (seen p).length ≤ m ∧ avoids I E p)
    (right : ∀ E : Bag, E.length ≤ (m+1)*m →
      ∃ q, R q ∧ (seen q).length ≤ m ∧ avoids I E q) :
    ∃ p q, A p ∧ R q ∧ cross I p q ∧ cross I q p := by
  apply Classical.byContradiction
  intro bad
  have force : ∀ j, j ≤ m+1 → ∃ E : Bag, E.length ≤ j*m ∧
      ∀ q, R q → avoids I E q → j ≤ load E (seen q) := by
    intro j
    induction j with
    | zero => exact fun _ => ⟨[], by simp, fun _ _ _ => Nat.zero_le _⟩
    | succ j ih =>
      intro hj
      obtain ⟨E, el, prev⟩ := ih (by omega)
      obtain ⟨p, hp, plen, fresh⟩ := left E
        (Nat.le_trans el (Nat.mul_le_mul_right _ (by omega)))
      refine ⟨seen p ++ E, ?_, ?_⟩
      · rw [List.length_append, Nat.succ_mul]
        omega
      intro q hq avoid
      have old := prev q hq (fun v hv he => avoid v hv (List.mem_append.mpr (.inr he)))
      have rev : cross I q p := fun v hv he => avoid v hv (List.mem_append.mpr (.inl he))
      have bump : load E (seen q) + 1 ≤ load (seen p ++ E) (seen q) := by
        apply Classical.byContradiction
        intro fail
        refine bad ⟨p, q, hp, hq, ?_, rev⟩
        intro v hv he
        by_cases was : v ∈ E
        · exact fresh v hv was
        · exact False.elim (fail (increase _ _ _ was (usedSeen hv) he))
      omega
  obtain ⟨E, el, h⟩ := force (m+1) (by omega)
  obtain ⟨q, hq, ql, av⟩ := right E el
  have bound := h q hq av
  rw [load, List.countP_eq_length_filter] at bound
  have := Nat.le_trans bound (List.length_filter_le _ _)
  omega

/- Finite family accounting. -/
noncomputable def cut (F : Family) (P : Bag → Prop) : Family := by
  classical
  exact F.filter (fun x => decide (P x))

theorem cutSub (F : Family) (P) : (cut F P).Sublist F := List.filter_sublist

theorem cutMem {F : Family} {P} {x : Bag} : x ∈ cut F P ↔ x ∈ F ∧ P x := by
  classical
  simp [cut]

theorem twoCover (F : Family) (P Q R : Bag → Prop) (h : ∀ x ∈ F, P x → Q x ∨ R x) :
    (cut F P).length ≤ (cut F Q).length + (cut F R).length := by
  classical
  induction F with
  | nil => simp [cut]
  | cons x xs ih =>
    have hc := h x (by simp)
    have ht := ih (fun y hy => h y (List.mem_cons_of_mem _ hy))
    simp only [cut, List.filter_cons, decide_eq_true_eq] at ht ⊢
    split <;> split <;> split <;> (try simp only [List.length_cons]) <;> (try omega)
    rename_i hp hq hr
    exact False.elim ((hc hp).elim hq hr)

theorem cover (F : Family) (P Q : Bag → Prop) (h : ∀ x ∈ F, P x ∨ Q x) :
    F.length ≤ (cut F P).length + (cut F Q).length := by
  have hh := twoCover F (fun _ => True) P Q (fun x hx _ => h x hx)
  have e : cut F (fun _ => True) = F := by simp [cut]
  rwa [e] at hh

theorem largest {W : Nat} (P : Nat → Bag → Prop) (F : Family) (pos : 0 < F.length)
    (h : ∀ x ∈ F, ∃ i, i < W ∧ P i x) :
    ∃ i, i < W ∧ F.length ≤ (cut F (P i)).length * W := by
  induction W generalizing F with
  | zero =>
    obtain ⟨x,hx⟩ := List.exists_mem_of_length_pos pos
    obtain ⟨i,hi,_⟩ := h x hx
    omega
  | succ w ih =>
    let G := cut F (fun x => ¬ P w x)
    let a := (cut F (P w)).length
    have split : F.length ≤ a + G.length := cover _ _ _ (fun x _ => Classical.em _)
    by_cases he : F.length ≤ a * (w+1)
    · exact ⟨w, Nat.lt_succ_self _, he⟩
    rw [Nat.mul_succ] at he
    have big : a*w < G.length := by omega
    have pg : 0 < G.length := by omega
    have runs : ∀ x ∈ G, ∃ i, i < w ∧ P i x := by
      intro x hx
      obtain ⟨xf, nx⟩ := cutMem.mp hx
      obtain ⟨i, hi, hp⟩ := h x xf
      have ne : i ≠ w := fun eq => nx (eq ▸ hp)
      exact ⟨i, by omega, hp⟩
    obtain ⟨i, hi, bound⟩ := ih G pg runs
    have le : (cut G (P i)).length ≤ (cut F (P i)).length := by
      have sub : G.Sublist F := cutSub _ _
      exact (sub.filter _).length_le
    have bigger := Nat.lt_of_mul_lt_mul_right (Nat.lt_of_lt_of_le big bound)
    refine ⟨i, by omega, Nat.le_trans ?_ (Nat.mul_le_mul_right _ le)⟩
    rw [Nat.mul_succ]
    omega

def clean (I E x : Bag) := ∀ v ∈ x, v ∈ E → v ∈ I
def light (B : Nat) (G : Family) (I : Bag) :=
  ∀ v, v ∉ I → (cut G (fun x => v ∈ x)).length * B ≤ G.length

theorem price {B : Nat} {G : Family} {I : Bag} (h : light B G I) (E : Bag) :
    G.length * B ≤ (cut G (clean I E)).length * B + E.length * G.length := by
  induction E with
  | nil =>
    have he : cut G (clean I []) = G := by simp [cut, clean]
    simp [he]
  | cons v E ih =>
    have step : (cut G (clean I E)).length * B ≤
        (cut G (clean I (v :: E))).length * B + G.length := by
      by_cases hv : v ∈ I
      · have eq : clean I (v :: E) = clean I E := by
          funext x
          apply propext
          constructor
          · exact fun c y hy he => c y hy (List.mem_cons_of_mem _ he)
          · intro c y hy he
            rcases List.mem_cons.mp he with eq | mem
            · exact eq.symm ▸ hv
            · exact c y hy mem
        rw [eq]
        omega
      · have sub := twoCover G (clean I E) (clean I (v::E)) (fun x => v ∈ x)
          (by
            intro x _ hx
            by_cases hvx : v ∈ x
            · exact Or.inr hvx
            left
            intro y hy he
            rcases List.mem_cons.mp he with eq | mem
            · exact False.elim (hvx (eq ▸ hy))
            · exact hx y hy mem)
        have hs := Nat.mul_le_mul_right B sub
        rw [Nat.add_mul] at hs
        exact Nat.le_trans hs (Nat.add_le_add_left (h v hv) _)
    rw [List.length_cons, Nat.succ_mul]
    omega

theorem half {B : Nat} {G : Family} {I : Bag} (h : light B G I) (E : Bag)
    (e : 2 * E.length ≤ B) (b : 0 < B) :
    G.length ≤ (cut G (clean I E)).length * 2 := by
  have a := price h E
  have s := Nat.mul_le_mul_right G.length e
  rw [Nat.mul_assoc, Nat.mul_comm B] at s
  apply Nat.le_of_mul_le_mul_right _ b
  rw [Nat.mul_right_comm]
  omega

/- At most one selected vertex in each of h^2 parts, with 2^(16*h)
   choices in each part. 'sparse' states only the product upper bound
   for subfamilies sharing a list of distinct vertices. -/
def size (h : Nat) := 2 ^ (16*h*(h*h))
def cap (h : Nat) := 4*h + h*(h*h+1)
def fixed (I : Bag) (F : Family) := ∀ x ∈ F, I ⊆ x
def sparse (h : Nat) (F : Family) :=
  ∀ G : Family, G.Sublist F → ∀ I : Bag, I.Nodup → fixed I G →
    G.length * 2^(16*h*I.length) ≤ size h
def mass (h b : Nat) (F : Family) (I : Bag) :=
  size h ≤ F.length * 2^(b + 4*h*I.length)

theorem massPos {h b : Nat} {F : Family} {I : Bag} (m : mass h b F I) :
    0 < F.length := by
  by_cases p : 0 < F.length
  · exact p
  · have z : F.length = 0 := by omega
    unfold mass size at m
    rw [z, Nat.zero_mul] at m
    exact False.elim ((Nat.not_lt_of_le m) (Nat.two_pow_pos _))

theorem massCost {h b t : Nat} {F G : Family} {I : Bag} (m : mass h b F I)
    (price : F.length ≤ G.length * 2^t) : mass h (b+t) G I := by
  unfold mass at *
  exact Nat.le_trans m (by
    rw [show b+t+4*h*I.length = t+(b+4*h*I.length) by omega, Nat.pow_add _ t,
      ← Nat.mul_assoc]
    exact Nat.mul_le_mul_right _ price)

theorem room {h b : Nat} {F : Family} {I : Bag} (big : 8 ≤ h) (mx : b ≤ cap h)
    (s : sparse h F) (f : fixed I F) (nd : I.Nodup) (m : mass h b F I) :
    I.length + 2 ≤ h*h - 1 := by
  have expLe := Nat.le_of_mul_le_mul_left
    (Nat.le_trans (s F (.refl F) I nd f) m) (massPos m)
  have e := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp expLe
  unfold cap at mx
  have raw : h * (16*I.length) ≤ h * (4+(h*h+1)+4*I.length) := by
    rw [Nat.mul_add, Nat.mul_add h 4, Nat.mul_comm h 4,
      ← Nat.mul_assoc, Nat.mul_comm h 16, ← Nat.mul_assoc h 4, Nat.mul_comm h 4]
    omega
  have := Nat.le_of_mul_le_mul_left raw (by omega)
  have := Nat.mul_le_mul big big
  omega

theorem sparse.sub {h : Nat} {F G : Family} (s : sparse h F) (hg : G.Sublist F) :
    sparse h G := fun K hk => s K (hk.trans hg)

theorem restore {h b : Nat} (big : 8 ≤ h) (mx : b ≤ cap h)
    (F : Family) (I : Bag) (s : sparse h F) (f : fixed I F) (nd : I.Nodup)
    (m : mass h b F I) :
    ∃ G : Family, ∃ J : Bag, G.Sublist F ∧ Ext I J ∧ fixed J G ∧ J.Nodup ∧
      mass h b G J ∧ light (2^(4*h)) G J := by
  suffices down : ∀ fuel, I.length + fuel = h*h →
      ∃ G : Family, ∃ J : Bag, G.Sublist F ∧ Ext I J ∧ fixed J G ∧ J.Nodup ∧
        mass h b G J ∧ light (2^(4*h)) G J by
    have := room big mx s f nd m
    exact down (h*h-I.length) (by omega)
  intro fuel
  induction fuel generalizing F I with
  | zero =>
    intro eq
    have := room big mx s f nd m
    omega
  | succ fuel ih =>
    intro eq
    by_cases ok : light (2^(4*h)) F I
    · exact ⟨F, I, .refl _, .refl _, f, nd, m, ok⟩
    have witness : ∃ v, v ∉ I ∧ F.length < (cut F (fun x => v ∈ x)).length * 2^(4*h) := by
      apply Classical.byContradiction
      intro bad
      exact ok (fun v hv => Nat.le_of_not_gt (fun gt => bad ⟨v, hv, gt⟩))
    obtain ⟨v, hv, gt⟩ := witness
    let G := cut F (fun x => v ∈ x)
    have sub : G.Sublist F := cutSub _ _
    have next : mass h b G (v :: I) := by
      have step : mass h (b+4*h) G I := massCost m (Nat.le_of_lt gt)
      unfold mass at *
      rwa [List.length_cons, Nat.mul_succ, show b + (4*h*I.length + 4*h) =
          b+4*h + 4*h*I.length by omega]
    have fix : fixed (v::I) G := by
      intro x hx y hy
      obtain ⟨mem, inx⟩ := cutMem.mp hx
      rcases List.mem_cons.mp hy with eq | mi
      · exact eq.symm ▸ inx
      · exact f _ mem mi
    obtain ⟨H, J, sh, ex, fj, dj, mj, lj⟩ :=
      ih G (v::I) (s.sub sub) fix (List.nodup_cons.mpr ⟨hv, nd⟩) next
        (by rw [List.length_cons]; omega)
    exact ⟨H, J, sh.trans sub, (longer hv).trans ex, fj, dj, mj, lj⟩

theorem fits {h d : Nat} (le : d+1 ≤ h) :
    2 * ((2^(d+1)+1)*2^(d+1)) ≤ 2^(4*h) := by
  have m := Nat.two_pow_pos (d+1)
  calc
    _ ≤ 2 * ((2^(d+1) + 2^(d+1)) * 2^(d+1)) :=
      Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ (by omega))
    _ = 2 ^ (1+(1+(d+1))+(d+1)) := by
      rw [Nat.pow_add 2 (1+(1+(d+1))), Nat.pow_add 2 1, Nat.pow_add 2 1,
        Nat.pow_one, Nat.mul_assoc 2 (2 * 2^(d+1)), Nat.two_mul (2^(d+1))]
    _ ≤ _ := Nat.pow_le_pow_right (by decide) (by omega)

theorem splitAccept {l r : Lang} {x : Bag} {p q : Path} (hl : l p) (hr : r q)
    (ok : ∀ e ∈ p ++ q, passes x e) : accepts l x ∧ accepts r x :=
  ⟨⟨p, hl, fun e he => ok e (List.mem_append.mpr (.inl he))⟩,
    ⟨q, hr, fun e he => ok e (List.mem_append.mpr (.inr he))⟩⟩

def output (K : Nat) (F : Family) (I : Bag) (R : Lang) (m : Nat) (p : Path) :=
  R p ∧ p.length = m ∧ Good K F I p

theorem avoidStep {h b d : Nat} {F G : Family} {J : Bag} {R : Lang}
    (sub : G.Sublist F) (s : sparse h G) (f : fixed J G) (nd : J.Nodup)
    (m : mass h b G J) (lit : light (2^(4*h)) G J)
    (all : ∀ x ∈ G, accepts R x) (le : d+1 ≤ h)
    (build : ∀ H : Family, sparse h H → fixed J H → J.Nodup →
      mass h (b+1) H J → (∀ x ∈ H, accepts R x) →
      ∃ p, output (h*h-1) H J R (2^d) p) :
    ∀ E : Bag, E.length ≤ (2^(d+1)+1) * 2^(d+1) →
    ∃ p, output (h*h-1) F J R (2^d) p ∧ (seen p).length ≤ 2^(d+1) ∧ avoids J E p := by
  intro E el
  let H := cut G (clean J E)
  have hg : H.Sublist G := cutSub _ _
  have pay : G.length ≤ H.length * 2^1 := half lit E
    (Nat.le_trans (Nat.mul_le_mul_left _ el) (fits le)) (Nat.two_pow_pos _)
  obtain ⟨p, ok, len, good⟩ := build H (s.sub hg)
    (fun x hx => f x (hg.subset hx)) nd (massCost m pay)
    (fun x hx => all x (hg.subset hx))
  have src : ∀ v ∈ used p, ∃ x ∈ F, v ∈ x := by
    intro v hv
    obtain ⟨x,hx,vx⟩ := good.src v hv
    exact ⟨x, sub.subset (hg.subset hx), vx⟩
  refine ⟨p, ⟨ok, len, src, good.consistent, good.live, good.colored⟩, ?_, ?_⟩
  · have bd := footprint p
    rw [Nat.pow_succ, Nat.mul_comm, ← len]
    exact bd
  · intro v hv ve
    obtain ⟨x,hx,vx⟩ := good.src v hv
    have hc : clean J E x := (cutMem.mp hx).2
    exact hc _ vx ve

/-- Main induction on the remaining number of bisections. -/
theorem extract {h : Nat} (big : 8 ≤ h) (d b : Nat) (F : Family) (I : Bag) (R : Lang)
    (width : shape (2^(h*h)) d R) (le : d ≤ h) (mx : b + d*(h*h+1) ≤ cap h)
    (s : sparse h F) (f : fixed I F) (nd : I.Nodup) (m : mass h b F I)
    (all : ∀ x ∈ F, accepts R x) :
    ∃ p, output (h*h-1) F I R (2^d) p := by
  induction d generalizing b F I R with
  | zero =>
    obtain ⟨x, hx⟩ := List.exists_mem_of_length_pos (massPos m)
    obtain ⟨p, hp, good⟩ := all x hx
    rw [shape] at width
    have len := width p hp
    obtain ⟨e, rfl⟩ := List.length_eq_one_iff.mp len
    exact ⟨[e], hp, rfl, leaf (room big (by omega) s f nd m) hx (f x hx)
      (good e List.mem_cons_self)⟩
  | succ d ih =>
    rw [shape] at width
    obtain ⟨L, U, shapes, split⟩ := width
    let both := fun i x => accepts (L i) x ∧ accepts (U i) x
    have choose : ∀ x ∈ F, ∃ i, i < 2^(h*h) ∧ both i x := by
      intro x hx
      obtain ⟨p, hp, good⟩ := all x hx
      obtain ⟨i, hi, p₁, p₂, l, r, rfl⟩ := (split p).mp hp
      exact ⟨i, hi, splitAccept l r good⟩
    obtain ⟨i, hi, cost⟩ := largest both F (massPos m) choose
    let P := cut F (both i)
    have sp : P.Sublist F := cutSub _ _
    rw [Nat.succ_mul] at mx
    obtain ⟨G, J, sg, ex, fj, dj, mg, lg⟩ :=
      restore big (b := b+h*h) (by omega) P I (s.sub sp)
        (fun x hx => f x (sp.subset hx)) nd (massCost m cost)
    have ok : ∀ x ∈ G, both i x := fun _ hx => (cutMem.mp (sg.subset hx)).2
    have bd : b+h*h+1+d*(h*h+1) ≤ cap h := by omega
    have get : ∀ A, shape (2^(h*h)) d A → (∀ x ∈ G, accepts A x) →
        ∀ E : Bag, E.length ≤ (2^(d+1)+1)*2^(d+1) →
        ∃ p, output (h*h-1) F J A (2^d) p ∧
           (seen p).length ≤ 2^(d+1) ∧ avoids J E p := by
      intro A sa aa
      apply avoidStep (sg.trans sp) (s.sub (sg.trans sp)) fj dj mg lg aa le
      intro H
      exact ih (b+h*h+1) H J A sa (by omega) bd
    obtain ⟨p, q, lp, rq, pq, qp⟩ := pair
      (get (L i) (shapes i hi).1 (fun x hx => (ok x hx).1))
      (get (U i) (shapes i hi).2 (fun x hx => (ok x hx).2))
    obtain ⟨ph, pn, pg⟩ := lp
    obtain ⟨qh, qn, qg⟩ := rq
    exact ⟨p ++ q, (split _).mpr ⟨i, hi, p, q, ph, qh, rfl⟩,
      by rw [List.length_append, pn, qn, Nat.pow_succ, Nat.mul_two],
      combine ex pg qg pq qp⟩

/-- A consistent path on a graph with fewer than k colors. -/
def admitsSmallColoring (R : Lang) (k : Nat) : Prop :=
  ∃ (E : Nat → Nat → Prop) (color : Nat → Nat) (p : Path),
    R p ∧
    (∀ a b, E a b → color a < k - 1 ∧ color b < k - 1 ∧ color a ≠ color b) ∧
    (∀ a b, Test.yes a b ∈ p → E a b) ∧
    (∀ a b, Test.no a b ∈ p → ¬ E a b)

/-- Only the subcube count and initial mass depend on the tuple family.
    Both positive and negative edge tests are retained. -/
theorem splice (h : Nat) (big : 8 ≤ h) (F : Family) (R : Lang)
    (program : shape (2^(h*h)) h R) (product : sparse h F)
    (many : size h ≤ F.length * 2^(4*h)) (all : ∀ x ∈ F, accepts R x) :
    admitsSmallColoring R (h*h) := by
  have m : mass h (4*h) F [] := by simpa [mass] using many
  have f : fixed [] F := fun _ _ => List.nil_subset _
  obtain ⟨p, hp, _, good⟩ := extract big h (4*h) F [] R program (Nat.le_refl _)
    (Nat.le_refl _) product f (by simp) m all
  obtain ⟨color, _, ok⟩ := good.colored
  exact ⟨fun a b => Test.yes a b ∈ p, color, p, hp, ok,
    fun _ _ yes => yes, fun a b no yes => good.consistent a b yes no⟩

#print axioms pair
#print axioms restore
#print axioms splice
end Short
