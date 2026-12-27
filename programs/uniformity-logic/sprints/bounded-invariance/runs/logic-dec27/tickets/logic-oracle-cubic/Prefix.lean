import Std.Tactic

/-!
Short signed paths, using a distribution on prefixes at a single state.
Test notation, endpoint and list-counting lemmas adapted from
logic-oracle-short/Splice.lean at 5e677cf7ab7de36df80febc5e870dfad6536a9a7.
Test lists are in reverse time order. Use one orientation per edge.
-/
namespace Cubic

abbrev Bag := List Nat
abbrev Family := List Bag

inductive Test where
  | free
  | yes (a b : Nat)
  | no (a b : Nat)
  deriving DecidableEq

abbrev Path := List Test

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

/-- At least one color in the first n+1 is missing from a list of n colors. -/
theorem vacant (n : Nat) (l : Bag) (hl : l.length ≤ n) :
    ∃ c, c ≤ n ∧ c ∉ l := by
  induction n generalizing l with
  | zero =>
    have : l = [] := List.eq_nil_of_length_eq_zero (by omega)
    exact ⟨0, Nat.le_refl _, by simp [this]⟩
  | succ n ih =>
    cases l with
    | nil => exact ⟨0, Nat.zero_le _, by simp⟩
    | cons a l =>
      let f := fun v : Nat => if v = n+1 then a else v
      obtain ⟨b,le,out⟩ := ih (l.map f) (by simpa using hl)
      by_cases ba : b = a
      · refine ⟨n+1, Nat.le_refl _, ?_⟩
        intro h
        rcases List.mem_cons.mp h with eq | hm
        · omega
        · exact out (List.mem_map.mpr ⟨_,hm,by simp [f,ba]⟩)
      · refine ⟨b,by omega,?_⟩
        intro h
        exact out (List.mem_map.mpr ⟨_, (List.mem_cons.mp h).resolve_left ba,
          if_neg (show b ≠ n+1 by omega)⟩)

abbrev Paint := Nat → Nat

def distinct (x U : Bag) (c : Paint) :=
  ∀ a ∈ U, a ∈ x → ∀ b ∈ U, b ∈ x → a ≠ b → c a ≠ c b

def covers (x U I : Bag) := ∀ v ∈ U, v ∈ x → v ∈ I

theorem addColor {x U I : Bag} {c : Paint} {K : Nat} (inj : distinct x U c)
    (range : ∀ v ∈ U, c v < K) (inc : covers x U I) (room : I.length < K) (a : Nat) :
    ∃ f : Paint, (∀ v ∈ U, f v = c v) ∧
      (∀ v ∈ a::U, f v < K) ∧ distinct x (a::U) f := by
  by_cases old : a ∈ U
  · have sub : a::U ⊆ U := by
      intro v hv
      rcases List.mem_cons.mp hv with rfl | h
      · exact old
      · exact h
    exact ⟨c, fun _ _ => rfl, fun v h => range v (sub h),
      fun v h m w k => inj v (sub h) m w (sub k)⟩
  obtain ⟨b,le,fresh⟩ := vacant I.length (I.map c) (by simp)
  let f := fun v => if v = a then b else c v
  have fa : f a = b := if_pos rfl
  have same : ∀ v ∈ U, f v = c v := by
    intro v hv
    exact if_neg (fun e : v = a => old (e ▸ hv))
  have diff : ∀ v ∈ U, v ∈ x → f a ≠ f v := by
    intro v hv hx
    rw [fa,same v hv]
    exact fun e => fresh (List.mem_map.mpr ⟨_, inc v hv hx, e.symm⟩)
  refine ⟨f,same,?_,?_⟩
  · intro v hv
    rcases List.mem_cons.mp hv with rfl | h
    · simp_all only [fa]; omega
    · rw [same v h]
      exact range v h
  · intro v hv hx w hw hy ne
    rcases List.mem_cons.mp hv with rfl | hn <;> rcases List.mem_cons.mp hw with rfl | hm
    · exact False.elim (ne rfl)
    · exact diff w hm hy
    · exact Ne.symm (diff v hn hx)
    · rw [same v hn, same w hm]
      exact inj v hn hx w hm hy ne

structure Legal (K : Nat) (x : Bag) (p : Path) : Prop where
  consistent : ∀ a b, Test.yes a b ∈ p → Test.no a b ∉ p
  neg : ∀ a b, Test.no a b ∈ p → ¬(a ∈ x ∧ b ∈ x)
  colors : ∃ c : Paint, (∀ v ∈ used p, c v < K) ∧
     (∀ a b, Test.yes a b ∈ p → c a ≠ c b) ∧ distinct x (used p) c

def ready (r : Nat) (x : Bag) (p : Path) :=
  Legal (r+2) x p ∧ ∃ I, I.length ≤ r ∧ covers x (used p) I

theorem positive {r a b : Nat} {x : Bag} {p : Path}
    (h : ready r x p) (ne : a ≠ b) (ax : a ∈ x) (bx : b ∈ x) :
    Legal (r+2) x (.yes a b :: p) := by
  obtain ⟨⟨ok,neg,c,range,prop,inj⟩, I,bnd,inc⟩ := h
  obtain ⟨f,fe,fr,fi⟩ := addColor inj range inc (by omega) b
  have sub : covers x (b :: used p) (b :: I) := by
    intro v hv vx
    rcases List.mem_cons.mp hv with rfl | h
    · exact List.mem_cons_self
    · exact List.mem_cons_of_mem _ (inc v h vx)
  obtain ⟨g,ge,gr,gi⟩ := addColor fi fr sub (by simp; omega) a
  refine ⟨?_,?_,g,gr,?_,gi⟩
  · intro i j hi hj
    have hn : Test.no i j ∈ p := (List.mem_cons.mp hj).resolve_left (by simp)
    rcases List.mem_cons.mp hi with eq | mem
    · cases eq
      exact neg _ _ hn ⟨ax,bx⟩
    · exact ok _ _ mem hn
  · intro i j h
    exact neg i j ((List.mem_cons.mp h).resolve_left (by simp))
  · intro i j h
    rcases List.mem_cons.mp h with eq | mem
    · cases eq
      exact gi _ (by simp) ax _ (by simp) bx ne
    · obtain ⟨a1,a2⟩ := endsYes mem
      rw [ge _ (List.mem_cons_of_mem _ a1), ge _ (List.mem_cons_of_mem _ a2),
        fe _ a1, fe _ a2]
      exact prop _ _ mem

theorem negative {r a b : Nat} {x : Bag} {p : Path}
    (h : ready r x p) (hn : ¬(a ∈ x ∧ b ∈ x)) (no : Test.yes a b ∉ p) :
    Legal (r+2) x (.no a b :: p) := by
  obtain ⟨⟨ok,neg,c,range,prop,inj⟩,_⟩ := h
  refine ⟨?_,?_,c,range,?_,inj⟩
  · intro i j hi hj
    have hp : Test.yes i j ∈ p := (List.mem_cons.mp hi).resolve_left (by simp)
    rcases List.mem_cons.mp hj with eq | mem
    · cases eq
      exact no hp
    · exact ok _ _ hp mem
  · intro i j h
    rcases List.mem_cons.mp h with eq | mem
    · cases eq
      exact hn
    · exact neg i j mem
  · intro i j h
    exact prop i j ((List.mem_cons.mp h).resolve_left (by simp))

noncomputable def cut {α : Type} (F : List α) (P : α → Prop) : List α := by
  classical
  exact F.filter (fun x => decide (P x))

theorem cutSub {α : Type} (F : List α) (P) : (cut F P).Sublist F := List.filter_sublist

theorem cutMem {α : Type} {F : List α} {P} {x : α} : x ∈ cut F P ↔ x ∈ F ∧ P x := by
  classical
  simp [cut]

theorem twoCover {α : Type} (F : List α) (P Q R : α → Prop) (h : ∀ x ∈ F, P x → Q x ∨ R x) :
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

theorem cover {α : Type} (F : List α) (P Q : α → Prop) (h : ∀ x ∈ F, P x ∨ Q x) :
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

theorem transfer {r : Nat} {x y I : Bag} {p : Path} (h : Legal (r+2) y p)
    (incl : I ⊆ y) (ok : clean I (seen p) x) (small : I.length ≤ r) :
    ready r x p := by
  obtain ⟨a,b,c,d,e,f⟩ := h
  have sub : covers x (used p) I := fun v hv vx => ok _ vx (usedSeen hv)
  refine ⟨⟨a,?_,c,d,e,?_⟩,I,small,sub⟩
  · intro i j h l
    obtain ⟨u,v⟩ := endsNo h
    exact b _ _ h ⟨incl (ok _ l.1 u), incl (ok _ l.2 v)⟩
  · intro i h u j k v
    exact f i h (incl (sub i h u)) j k (incl (sub j k v))

/-- A list of tuples has at most M rows after fixing r+1 distinct vertices. -/
def capped (r M : Nat) (F : Family) :=
  ∀ G : Family, G.Sublist F → ∀ I : Bag, I.Nodup → I.length = r+1 →
    (∀ x ∈ G, I ⊆ x) → G.length ≤ M

theorem restoreAux {r M B : Nat} {F : Family} (bound : capped r M F)
    (n : Nat) (J : Bag) (F' : Family) (sub : F'.Sublist F) (nd : J.Nodup)
    (fix : ∀ x ∈ F', J ⊆ x) (budget : J.length + n = r+1)
    (big : M * B^n < F'.length) :
    ∃ G : Family, G.Sublist F ∧ 0 < G.length ∧
      ∃ I : Bag, I.length ≤ r ∧ (∀ x ∈ G, I ⊆ x) ∧ light B G I := by
  induction n generalizing J F' with
  | zero =>
    simp only [Nat.pow_zero, Nat.mul_one] at big
    exact False.elim (Nat.not_lt_of_le (bound F' sub J nd budget fix) big)
  | succ n ih =>
    by_cases good : light B F' J
    · exact ⟨F',sub,by omega,J,by omega,fix,good⟩
    unfold light at good
    obtain ⟨v,hv⟩ := Classical.not_forall.mp good
    by_cases mem : v ∈ J
    · exact False.elim (hv fun no => False.elim (no mem))
    have gt : F'.length < (cut F' (fun x => v ∈ x)).length * B :=
      Nat.lt_of_not_ge (fun h => hv fun _ => h)
    rw [Nat.pow_succ, ← Nat.mul_assoc] at big
    refine ih (v::J) (cut F' (fun x => v ∈ x)) ((cutSub _ _).trans sub)
      (List.nodup_cons.mpr ⟨mem,nd⟩) ?_ (by rw [List.length_cons]; omega)
      (Nat.lt_of_mul_lt_mul_right (Nat.lt_trans big gt))
    intro x hx i hi
    obtain ⟨hm,here⟩ := cutMem.mp hx
    rcases List.mem_cons.mp hi with rfl | a
    · exact here
    · exact fix x hm a

theorem restore {r M B : Nat} {F : Family} (bound : capped r M F)
    (big : M * B^(r+1) < F.length) :
    ∃ G : Family, G.Sublist F ∧ 0 < G.length ∧
      ∃ I : Bag, I.length ≤ r ∧ (∀ x ∈ G, I ⊆ x) ∧ light B G I :=
  restoreAux bound _ [] F (List.Sublist.refl _) (by simp) (by simp) (by simp) big

/- All masses use lists with a positive integer denominator. Missing rows
   are lost mass. Repetition changes the denominator without rounding. -/
abbrev Ensemble := List Path
abbrev Pool := Path → Prop

def mass (L : Ensemble) (v : Nat) :=
  L.countP (fun p => decide (v ∈ used p))

def copies (L : Ensemble) : Nat → Ensemble
  | 0 => []
  | n+1 => L ++ copies L n

theorem copies_len (L : Ensemble) (n : Nat) :
    (copies L n).length = n * L.length := by
  induction n with
  | zero => simp [copies]
  | succ n ih => simp only [copies, List.length_append, ih, Nat.succ_mul]; omega

theorem copies_mem (L : Ensemble) (n : Nat) : copies L n ⊆ L := by
  induction n with
  | zero => simp [copies]
  | succ n ih =>
    intro p hp
    exact (List.mem_append.mp hp).elim id (fun h => ih h)

theorem copies_mass (L : Ensemble) (n v : Nat) :
    mass (copies L n) v = n * mass L v := by
  induction n with
  | zero => simp [copies,mass]
  | succ n ih =>
    simp only [copies,mass,List.countP_append,Nat.succ_mul] at ih ⊢
    omega

structure Limits (B loss d : Nat) (L : Ensemble) : Prop where
  ub : L.length ≤ d
  lb : d * B ≤ L.length * B + d * loss

def Pack (B s loss d : Nat) (x : Bag) (R : Pool) :=
  ∃ L : Ensemble, Limits B loss d L ∧ (∀ p ∈ L, R p) ∧
    ∀ v, v ∉ x → mass L v * B ≤ d * s

def credit (B s loss : Nat) (x : Bag) (R : Pool) :=
  ∃ d, 0 < d ∧ Pack B s loss d x R

theorem enlarge {B s loss d : Nat} {x : Bag} {R : Pool}
    (h : Pack B s loss d x R) (n : Nat) : Pack B s loss (n*d) x R := by
  obtain ⟨L,⟨ub,lb⟩,all,rare⟩ := h
  refine ⟨copies L n, ⟨?_,?_⟩, fun _ hp => all _ (copies_mem _ _ hp), ?_⟩
  · rw [copies_len]
    exact Nat.mul_le_mul_left n ub
  · rw [copies_len]
    simpa only [Nat.mul_add,Nat.mul_assoc] using Nat.mul_le_mul_left n lb
  · intro v hv
    rw [copies_mass]
    simpa only [Nat.mul_assoc] using Nat.mul_le_mul_left n (rare v hv)

theorem common {B s loss : Nat} {R : Bag → Pool} (G : Family)
    (h : ∀ y ∈ G, credit B s loss y (R y)) :
    ∃ d, 0 < d ∧ ∀ y ∈ G, Pack B s loss d y (R y) := by
  induction G with
  | nil => exact ⟨1, by omega, by simp⟩
  | cons y G ih =>
    obtain ⟨n,hn,head⟩ := h _ List.mem_cons_self
    obtain ⟨d,hd,tail⟩ := ih (fun z hz => h z (List.mem_cons_of_mem _ hz))
    refine ⟨n*d,Nat.mul_pos hn hd,?_⟩
    intro z hz
    rcases List.mem_cons.mp hz with rfl | hz
    · rw [Nat.mul_comm]; exact enlarge head d
    · exact enlarge (tail z hz) n

theorem appendLimits {B loss n m : Nat} {L H : Ensemble}
    (a : Limits B loss n L) (b : Limits B loss m H) :
    Limits B loss (n+m) (L++H) := by
  constructor
  · rw [List.length_append]
    exact Nat.add_le_add a.ub b.ub
  · rw [List.length_append, Nat.add_mul, Nat.add_mul, Nat.add_mul]
    have := Nat.add_le_add a.lb b.lb
    omega

theorem mixture {B s loss d : Nat} {R : Bag → Pool} (G : Family)
    (h : ∀ y ∈ G, Pack B s loss d y (R y)) :
    ∃ L : Ensemble, Limits B loss (G.length*d) L ∧
      (∀ p ∈ L, ∃ y ∈ G, R y p) ∧ ∀ v, mass L v * B ≤
        G.length*d*s + (cut G (fun y => v ∈ y)).length*d*B := by
  induction G with
  | nil => exact ⟨[], ⟨by simp, by simp⟩, by simp, by simp [mass]⟩
  | cons y G ih =>
    obtain ⟨H,a,b,c⟩ := h y List.mem_cons_self
    obtain ⟨L,i,j,k⟩ := ih (fun z hz => h z (List.mem_cons_of_mem _ hz))
    refine ⟨H++L,?_,?_,?_⟩
    · rw [List.length_cons, Nat.succ_mul, Nat.add_comm]
      exact appendLimits a i
    · intro p hp
      rcases List.mem_append.mp hp with e | f
      · exact ⟨y,List.mem_cons_self,b p e⟩
      obtain ⟨z,hz,zp⟩ := j p f
      exact ⟨z,List.mem_cons_of_mem _ hz,zp⟩
    · intro v
      have me : mass (H++L) v = mass H v + mass L v := List.countP_append
      rw [me, Nat.add_mul, List.length_cons, Nat.succ_mul, Nat.add_mul]
      have prev := k v
      by_cases vy : v ∈ y
      · have top : mass H v * B ≤ d*B := Nat.mul_le_mul_right B
          (Nat.le_trans List.countP_le_length a.ub)
        have len : (cut (y::G) (fun z => v ∈ z)).length =
            (cut G (fun z => v ∈ z)).length+1 := by simp [cut,List.filter_cons,vy]
        rw [len,Nat.succ_mul,Nat.add_mul]
        omega
      · have len : cut (y::G) (fun z => v ∈ z) =
            cut G (fun z => v ∈ z) := by simp [cut,List.filter_cons,vy]
        rw [len]
        have := c v vy
        omega

/-- The number of compatible pairs in a rectangle of rows and recipients. -/
noncomputable def pairs (I : Bag) (G : Family) (L : Ensemble) : Nat :=
  (G.map (fun x => (cut L (fun p => clean I (seen p) x)).length)).sum

theorem pairsStep (I : Bag) (G : Family) (p : Path) (L : Ensemble) :
    pairs I G (p::L) = (cut G (clean I (seen p))).length + pairs I G L := by
  classical
  induction G with
  | nil => simp [pairs,cut]
  | cons x G ih =>
    simp only [pairs, List.map_cons, List.sum_cons, cut, List.filter_cons,
      decide_eq_true_eq] at ih ⊢
    by_cases e : clean I (seen p) x <;> simp only [e,if_true,if_false,List.length_cons] <;> omega

theorem pairsBound {B T : Nat} {I : Bag} {G : Family} (h : light B G I)
    (L : Ensemble) (len : ∀ p ∈ L, p.length ≤ T) :
    G.length * (L.length * B) ≤ pairs I G L * B + G.length * (L.length * (2*T)) := by
  induction L with
  | nil => simp
  | cons p L ih =>
    have one := price h (seen p)
    have size := Nat.le_trans (footprint p) (Nat.mul_le_mul_left 2 (len p List.mem_cons_self))
    have b := Nat.le_trans one (Nat.add_le_add_left (Nat.mul_le_mul_right G.length size) _)
    rw [Nat.mul_comm (2*T)] at b
    have rest := ih (fun q hq => len q (List.mem_cons_of_mem _ hq))
    rw [pairsStep, List.length_cons, Nat.succ_mul, Nat.succ_mul, Nat.mul_add,
      Nat.add_mul, Nat.mul_add]
    omega

theorem most (I : Bag) (G : Family) (L : Ensemble) (pos : 0 < G.length) :
    ∃ x ∈ G, pairs I G L ≤ G.length * (cut L (fun p => clean I (seen p) x)).length := by
  induction G with
  | nil => simp at pos
  | cons x G ih =>
    have first : pairs I (x::G) L =
        (cut L (fun p => clean I (seen p) x)).length + pairs I G L := by simp [pairs]
    rw [first]
    by_cases gt : 0 < G.length
    · obtain ⟨y,hy,top⟩ := ih gt
      let f := fun z => (cut L (fun p => clean I (seen p) z)).length
      by_cases le : f x ≤ f y
      · refine ⟨y,List.mem_cons_of_mem _ hy,?_⟩
        rw [List.length_cons, Nat.succ_mul,Nat.add_comm]
        exact Nat.add_le_add top le
      · refine ⟨x,List.mem_cons_self,?_⟩
        rw [List.length_cons,Nat.succ_mul,Nat.add_comm]
        exact Nat.add_le_add (Nat.le_trans top
          (Nat.mul_le_mul_left _ (Nat.le_of_not_le le))) (Nat.le_refl _)
    · have : G = [] := List.eq_nil_of_length_eq_zero (by omega)
      exact ⟨x,List.mem_cons_self,by simp [this,pairs]⟩

theorem cleanMass (v : Nat) (L : Ensemble) (R : Pool) : mass (cut L R) v ≤ mass L v := by
  unfold mass
  rw [List.countP_eq_length_filter,List.countP_eq_length_filter]
  exact ((cutSub L R).filter _).length_le

theorem reuse {B s loss r T : Nat} {G : Family} {I : Bag} {R : Pool}
    (pos : 0 < G.length) (incl : ∀ y ∈ G, I ⊆ y)
    (small : I.length ≤ r) (lit : light B G I)
    (len : ∀ p, R p → p.length ≤ T)
    (h : ∀ y ∈ G, credit B s loss y (fun p => R p ∧ Legal (r+2) y p)) :
    ∃ x ∈ G, credit B (s+1) (loss + 2*T) x (fun p => R p ∧ ready r x p) := by
  obtain ⟨d,hd,all⟩ := common (R := fun y p => R p ∧ Legal (r+2) y p) G h
  obtain ⟨L,⟨ub,lb⟩,each,rare⟩ := mixture (R := fun y p => R p ∧ Legal (r+2) y p) G all
  obtain ⟨x,hx,w⟩ := most I G L pos
  let keep := fun p => clean I (seen p) x
  refine ⟨x,hx, G.length*d,Nat.mul_pos pos hd,cut L keep,
    ⟨Nat.le_trans (cutSub _ _).length_le ub,?_⟩,?_,?_⟩
  · have a := pairsBound (T := T) lit L (by
      intro p hp
      obtain ⟨_,_,b,_⟩ := each p hp
      exact len p b)
    have e := Nat.le_trans a (Nat.add_le_add (Nat.mul_le_mul_right B w)
      (Nat.mul_le_mul_left G.length (Nat.mul_le_mul_right (2*T) ub)))
    rw [Nat.mul_assoc G.length, ← Nat.mul_add] at e
    have h' : L.length*B ≤ (cut L keep).length * B + G.length*d*(2*T) :=
      Nat.le_of_mul_le_mul_left e pos
    rw [Nat.mul_add (G.length*d) loss]
    omega
  · intro p hp
    obtain ⟨hl,ok⟩ := cutMem.mp hp
    obtain ⟨y,hy,t,u⟩ := each p hl
    exact ⟨t, transfer u (incl y hy) ok small⟩
  · intro v hv
    have n : v ∉ I := fun hi => hv (incl x hx hi)
    have t := Nat.mul_le_mul_right d (lit v n)
    rw [Nat.mul_right_comm] at t
    rw [Nat.mul_succ]
    exact Nat.le_trans (Nat.mul_le_mul_right B (cleanMass v L keep))
      (Nat.le_trans (rare v) (Nat.add_le_add_left t _))

/- Work directly with layered nondeterministic programs. The first argument
   of a transition is the time before the step, then the two state names. -/
abbrev Step := Nat → Nat → Nat → Test → Prop

def walk (W : Nat) (E : Step) : Nat → Nat → Pool
  | 0, i, p => i = 0 ∧ p = []
  | s+1, u, p => ∃ i, i < W ∧ ∃ q e, walk W E s i q ∧ E s i u e ∧ p = e::q

theorem walkLen {W s u : Nat} {E : Step} {p : Path}
    (h : walk W E s u p) : p.length = s := by
  induction s generalizing u p with
  | zero => rw [walk] at h; simp [h.2]
  | succ s ih =>
    rw [walk] at h
    obtain ⟨_,_,q,e,hq,_,rfl⟩ := h
    rw [List.length_cons, ih hq]

def good (W T r B : Nat) (E : Step) (s u : Nat) (x : Bag) :=
  credit B s (s*(3*T)) x (fun p => walk W E s u p ∧ ready r x p)

theorem start (W T r B : Nat) (E : Step) (x : Bag) : good W T r B E 0 0 x := by
  refine ⟨1,by omega,[[]],⟨by simp,by simp⟩,?_,by simp [mass,used]⟩
  intro p hp
  have : p = [] := by simpa using hp
  subst p
  refine ⟨by simp [walk], ⟨?_,?_,fun _ => 0,?_,?_,?_⟩,[],by simp,?_⟩ <;>
    simp [distinct, covers, used]

/-- Keep only prefixes with no earlier positive occurrence of a new no edge.
    One endpoint of the no edge suffices to bound the lost mass. -/
def keepFor : Test → Pool
  | .no a b, p => Test.yes a b ∉ p
  | _, _ => True

theorem advanceLegal {x : Bag} {e : Test} {p : Path} {r : Nat}
    (pass : passes x e) (h : ready r x p) (kept : keepFor e p) :
    Legal (r+2) x (e::p) := by
  cases e with
  | yes a b => exact positive h pass.1 pass.2.1 pass.2.2
  | no a b => exact negative h pass kept
  | free =>
    obtain ⟨ok,neg,c,range,prop,inj⟩ := h.1
    refine ⟨?_,?_,c,range,?_,inj⟩
    · simpa using ok
    · simpa using neg
    · simpa using prop

theorem pay {B s d : Nat} {L : Ensemble} {x : Bag} {e : Test}
    (pass : passes x e) (rare : ∀ v, v ∉ x → mass L v * B ≤ d * s) :
    L.length*B ≤ (cut L (keepFor e)).length*B + d*s := by
  cases e with
  | free | yes _ _ =>
    have eq : ∀ Q : Pool, (∀ p, Q p) → cut L Q = L := by
      intro Q ok
      unfold cut
      apply List.filter_eq_self.mpr
      intro p _
      simp [ok]
    rw [eq _ (by simp [keepFor])]
    omega
  | no a b =>
    have one : ∃ v, v ∉ x ∧ ∀ p : Path, Test.yes a b ∈ p → v ∈ used p := by
      by_cases h : a ∈ x
      · exact ⟨b,fun hb => pass ⟨h,hb⟩,fun _ hp => (endsYes hp).2⟩
      · exact ⟨a,h,fun _ hp => (endsYes hp).1⟩
    obtain ⟨v,hv,side⟩ := one
    have cl := cover L (keepFor (.no a b)) (fun p => v ∈ used p) (by
      intro p _
      by_cases eq : Test.yes a b ∈ p
      · exact Or.inr (side p eq)
      · exact Or.inl eq)
    have ub : (cut L (fun p => v ∈ used p)).length = mass L v := by
      unfold mass cut
      rw [List.countP_eq_length_filter]
      apply congrArg List.length
      apply congrArg (fun f : Path → Bool => L.filter f)
      funext p
      apply Bool.eq_iff_iff.mpr
      simp only [decide_eq_true_eq]
    have t := Nat.mul_le_mul_right B cl
    rw [Nat.add_mul,ub] at t
    exact Nat.le_trans t (Nat.add_le_add_left (rare v hv) _)

theorem stepMass {x : Bag} {e : Test} (pass : passes x e) (v : Nat)
    (out : v ∉ x) (L : Ensemble) : mass (L.map (e :: ·)) v = mass L v := by
  have off : v ∉ hits e := by
    cases e with
    | free | no _ _ => simp [hits]
    | yes a b =>
      intro h
      rcases (show v = a ∨ v = b by simpa [hits] using h) with rfl | rfl
      · exact out pass.2.1
      · exact out pass.2.2
  simp only [mass,List.countP_map]
  congr 1
  funext p
  simp [Function.comp, used, off]

def reaches (W T r B : Nat) (E : Step) (s u : Nat) (x : Bag) :=
  ∃ i, i < W ∧ ∃ e, good W T r B E s i x ∧ E s i u e ∧ passes x e

theorem advance {W T r B s u : Nat} {E : Step} {x : Bag} (time : s < T)
    (h : reaches W T r B E s u x) :
    credit B s (s*(3*T) + T) x (fun p => walk W E (s+1) u p ∧ Legal (r+2) x p) := by
  obtain ⟨i,hi,e,⟨d,hd,L,⟨ub,lb⟩,all,rare⟩,tr,pass⟩ := h
  let H := cut L (keepFor e)
  refine ⟨d,hd,H.map (e :: ·),⟨?_,?_⟩,?_,?_⟩
  · rw [List.length_map]
    exact Nat.le_trans (cutSub _ _).length_le ub
  · have t : L.length*B ≤ H.length*B + d*s := pay pass rare
    have le := Nat.mul_le_mul_left d (Nat.le_of_lt time)
    rw [List.length_map, Nat.mul_add d]
    omega
  · intro q hq
    obtain ⟨p, hp,rfl⟩ := List.mem_map.mp hq
    obtain ⟨hl,ok⟩ := cutMem.mp hp
    obtain ⟨w,j⟩ := all p hl
    exact ⟨by rw [walk]; exact ⟨i,hi,p,e,w,tr,rfl⟩, advanceLegal pass j ok⟩
  · intro v hv
    rw [stepMass pass v hv]
    exact Nat.le_trans (Nat.mul_le_mul_right B (cleanMass v L _)) (rare v hv)

def failure (W T r B : Nat) (E : Step) (s u : Nat) (x : Bag) :=
  reaches W T r B E s u x ∧ ¬good W T r B E (s+1) u x

theorem oneState {W T r B M s u : Nat} {E : Step} {F : Family} (time : s < T)
    (bound : capped r M F) (fail : ∀ x ∈ F, failure W T r B E s u x) :
    F.length ≤ M*B^(r+1) := by
  apply Nat.le_of_not_gt
  intro gt
  obtain ⟨G,sub,pos,I,small,fix,lit⟩ := restore bound gt
  have a := reuse (s := s) (loss := s*(3*T)+T) (T := T) (R := walk W E (s+1) u)
    pos fix small lit (fun _ hw => Nat.le_trans (Nat.le_of_eq (walkLen hw)) time)
    (fun _ hy => advance time (fail _ (sub.subset hy)).1)
  obtain ⟨x,hx,cr⟩ := a
  rw [show s*(3*T)+T+2*T = (s+1)*(3*T) by rw [Nat.succ_mul s]; omega] at cr
  exact (fail _ (sub.subset hx)).2 cr

def accepted (W : Nat) (E : Step) (s u : Nat) (x : Bag) :=
  ∃ p, walk W E s u p ∧ ∀ e ∈ p, passes x e

/-- A graph with a proper coloring using the integers below K. Edges
    are named in canonical order, so only that order is interpreted. -/
def smallAccept (W : Nat) (E : Step) (s u K : Nat) :=
  ∃ (p : Path) (A : Nat → Nat → Prop) (c : Paint), walk W E s u p ∧
    (∀ a b, A a b → c a < K ∧ c b < K ∧ c a ≠ c b) ∧
    (∀ a b, Test.yes a b ∈ p → A a b) ∧ (∀ a b, Test.no a b ∈ p → ¬A a b)

theorem finish {W T r B u : Nat} {E : Step} {x : Bag}
    (slack : T*(3*T) < B) (h : good W T r B E T u x) :
    smallAccept W E T u (r+2) := by
  obtain ⟨d,hd,L,⟨_,lb⟩,all,_⟩ := h
  have pos : 0 < L.length := by
    apply Nat.lt_of_not_ge
    intro e
    have := Nat.mul_lt_mul_of_pos_left slack hd
    rw [show L.length = 0 by omega, Nat.zero_mul, Nat.zero_add] at lb
    omega
  obtain ⟨p,hp⟩ := List.exists_mem_of_length_pos pos
  obtain ⟨w,⟨ok,_,c,range,prop,_⟩,_⟩ := all p hp
  refine ⟨p,fun a b => Test.yes a b ∈ p,c,w,?_,fun _ _ h => h,?_⟩
  · intro a b e
    obtain ⟨m,n⟩ := endsYes e
    exact ⟨range _ m,range _ n,prop _ _ e⟩
  · exact fun a b hn hy => ok a b hy hn

theorem first {W T r B s u : Nat} {E : Step} {x : Bag} (width : u < W)
    (path : accepted W E s u x) (bad : ¬good W T r B E s u x) :
    ∃ j, j < s ∧ ∃ i, i < W ∧ failure W T r B E j i x := by
  induction s generalizing u with
  | zero =>
    obtain ⟨p,w,_⟩ := path
    rw [walk] at w
    obtain ⟨rfl,_⟩ := w
    exact False.elim (bad (start _ _ _ _ _ _))
  | succ s ih =>
    obtain ⟨p,w,ok⟩ := path
    rw [walk] at w
    obtain ⟨i,hi,q,e,part,tr,rfl⟩ := w
    by_cases g : good W T r B E s i x
    · exact ⟨s,Nat.lt_succ_self _,u,width,
        ⟨i,hi,e,g,tr,ok _ List.mem_cons_self⟩,bad⟩
    · have a : accepted W E s i x :=
        ⟨q,part,fun a ha => ok a (List.mem_cons_of_mem _ ha)⟩
      obtain ⟨j,hj,o⟩ := ih hi a g
      exact ⟨j,Nat.lt_succ_of_lt hj,o⟩

/-- Put k = r+3 and M = D² for distinct tuples on D labels per part.
    Then the exponent of B is k-2 and the width is paid once. -/
theorem bound (W T r B M u : Nat) (E : Step) (F : Family)
    (width : u < W) (slack : T*(3*T) < B)
    (cube : capped r M F)
    (sound : ¬smallAccept W E T u (r+2))
    (paths : ∀ x ∈ F, accepted W E T u x) :
    F.length ≤ M*B^(r+1)*W*T := by
  by_cases pos : 0 < F.length
  · let bad := fun j x => ∃ i, i < W ∧ failure W T r B E j i x
    have hit : ∀ x ∈ F, ∃ j, j < T ∧ bad j x :=
      fun x hx => first width (paths x hx) (fun g => sound (finish slack g))
    obtain ⟨j,hj,t⟩ := largest bad F pos hit
    let G := cut F (bad j)
    have pg : 0 < G.length := by
      apply Nat.lt_of_not_ge
      intro e
      change F.length ≤ G.length * T at t
      rw [show G.length = 0 by omega, Nat.zero_mul] at t
      omega
    obtain ⟨i,_,w⟩ := largest (failure W T r B E j) G pg (fun _ h => (cutMem.mp h).2)
    let H := cut G (failure W T r B E j i)
    have sub : H.Sublist F := (cutSub G _).trans (cutSub F _)
    have cap : capped r M H := fun K h => cube K (h.trans sub)
    have one := oneState (E := E) (T := T) (W := W) (u := i) (B := B) hj cap
      (fun _ hx => (cutMem.mp hx).2)
    exact Nat.le_trans t (Nat.mul_le_mul_right T
      (Nat.le_trans w (Nat.mul_le_mul_right W one)))
  · omega

theorem powStrict {t i j : Nat} (base : 1 < t) (h : i < j) : t^i < t^j := by
  have pos : 0 < t^i := Nat.pow_pos (by omega)
  have lt : t^i < t^(i+1) := by
    rw [Nat.pow_succ]
    simpa using Nat.mul_lt_mul_of_pos_left base pos
  exact Nat.lt_of_lt_of_le lt (Nat.pow_le_pow_right (by omega) h)

theorem budget {T : Nat} (big : 4 ≤ T) : T*(3*T) < T^4 := by
  have lt : 3 < T^2 := by
    have b : 4^2 ≤ T^2 := Nat.pow_le_pow_left big 2
    omega
  have pos : 0 < T := by omega
  have t := Nat.mul_lt_mul_of_pos_left (Nat.mul_lt_mul_of_pos_right lt pos) pos
  rw [Nat.mul_comm (T^2) T, ← Nat.mul_assoc T T, ← Nat.pow_two, ← Nat.pow_add] at t
  exact t

/-- T = 2^h, W = T^h, D = T^16, M = D². The exceptional fraction
    times T^4 is strictly below one, even with h parts. -/
theorem short (h u : Nat) (large : 8 ≤ h) (E : Step) (F : Family)
    (width : u < (2^h)^h)
    (cube : capped (h-3) ((2^h)^32) F)
    (sound : ¬smallAccept ((2^h)^h) E (2^h) u (h-1))
    (paths : ∀ x ∈ F, accepted ((2^h)^h) E (2^h) u x) :
    F.length * (2^h)^4 < ((2^h)^16)^h := by
  let T := 2^h
  have big : 4 ≤ T := Nat.pow_le_pow_right (n := 2) (i := 2) (by decide) (by omega)
  have k : h-3+2 = h-1 := by omega
  have h1 := bound (T^h) T (h-3) (T^4) (T^32) u E F width (budget big) cube
    (by rw [k]; exact sound) paths
  apply Nat.lt_of_le_of_lt (Nat.mul_le_mul_right (T^4) h1)
  change T^32 * (T^4)^(h-3+1) * T^h * T * T^4 < (T^16)^h
  rw [← Nat.pow_mul T 4, ← Nat.pow_mul T 16, ← Nat.pow_add, ← Nat.pow_add,
      ← Nat.pow_succ, ← Nat.pow_add]
  exact powStrict (by omega) (by omega)

#print axioms short
#print axioms restore
#print axioms reuse
#print axioms oneState
#print axioms bound

end Cubic
