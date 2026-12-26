import Std

/- A stock contains wires, represented by their values on the entire input space.
Each step pays once and makes its result freely reusable. The first two numbers
before the answer count all gates and the NOT gates among them. The third counts
the prefix through the last NOT, zero when there is none. -/
namespace Adjacent

abbrev Wire (X : Type) := X → Prop
abbrev Stock (X : Type) := Wire X → Prop
abbrev OrdRel (X : Type) := X → X → Prop
variable {X Y : Type}

def add (L : Stock X) (w : Wire X) : Stock X := fun v => L v ∨ v = w
def op (c : Bool) (a b : Wire X) : Wire X :=
  fun x => if c then a x ∧ b x else a x ∨ b x
def inv (w : Wire X) : Wire X := fun x => ¬w x

inductive Dag : Stock X → Nat → Nat → Nat → Wire X → Prop where
| out {L : Stock X} {w} : L w → Dag L 0 0 0 w
| bin {L : Stock X} {a b s q p f} (c : Bool) : L a → L b →
    Dag (add L (op c a b)) s q p f → Dag L (s+1) q (if q = 0 then p else p+1) f
| neg {L : Stock X} {g s q p f} : L g →
    Dag (add L (inv g)) s q p f → Dag L (s+1) (q+1) (p+1) f

def inc (r : OrdRel X) (f : Wire X) := ∀ x y, r x y → f x → f y
def agrees (R : X → Y → Prop) (f : Wire X) (h : Wire Y) :=
  ∀ x y, R x y → (f x ↔ h y)

variable {L : Stock X} {s q p : Nat} {f : Wire X}

theorem retag (D : Dag L s q p f) (R : X → Y → Prop) (M : Stock Y)
    (h : ∀ w, L w → ∃ v, M v ∧ agrees R w v) :
    ∃ u, Dag M s q p u ∧ agrees R f u := by
  induction D generalizing M with
  | out hw =>
    obtain ⟨v,hv,eq⟩ := h _ hw
    exact ⟨v,.out hv,eq⟩
  | bin c ha hb _ ih =>
    obtain ⟨a,aa,ea⟩ := h _ ha
    obtain ⟨b,bb,eb⟩ := h _ hb
    obtain ⟨u,du,eu⟩ := ih (add M (op c a b)) (by
      rintro w (hw | rfl)
      · obtain ⟨v,hv,ev⟩ := h w hw
        exact ⟨v,.inl hv,ev⟩
      · exact ⟨_,.inr rfl,fun x y e => by simp only [op,ea x y e,eb x y e]⟩)
    exact ⟨u,.bin c aa bb du,eu⟩
  | neg hg _ ih =>
    obtain ⟨g,gg,eg⟩ := h _ hg
    obtain ⟨u,du,eu⟩ := ih (add M (inv g)) (by
      rintro w (hw | rfl)
      · obtain ⟨v,hv,ev⟩ := h w hw
        exact ⟨v,.inl hv,ev⟩
      · exact ⟨_,.inr rfl,fun x y e => not_congr (eg x y e)⟩)
    exact ⟨u,.neg gg du,eu⟩

def maj (a b v : Wire X) := op false (op true a b) (op true (op false a b) v)

theorem finish (D : Dag L s q p f) {a b} (ha : L a) (hb : L b) :
    Dag L (s+4) q p (maj a b f) := by
  induction D with
  | out hf =>
    exact .bin true ha hb (.bin false (.inl ha) (.inl hb)
      (.bin true (.inr rfl) (.inl (.inl hf))
        (.bin false (.inl (.inl (.inr rfl))) (.inr rfl) (.out (.inr rfl)))))
  | bin c hx hy _ ih => exact .bin c hx hy (ih (.inl ha) (.inl hb))
  | neg hg _ ih => exact .neg hg (ih (.inl ha) (.inl hb))

def liftW (a : Wire X) : Wire (X × Prop) := fun w => a w.1
def fresh (L : Stock X) : Stock (X × Prop) :=
  fun v => (∃ w, L w ∧ v = liftW w) ∨ v = Prod.snd
def prodR (r : OrdRel X) : OrdRel (X × Prop) := fun a b => r a.1 b.1 ∧ (a.2 → b.2)

theorem first {g : Wire X} (hg : L g) (D : Dag (add L (inv g)) s q p f) :
    Dag (fresh L) (s+4) q p (maj (liftW g) Prod.snd (liftW f)) := by
  obtain ⟨h,dh,eq⟩ := retag D (fun x y => y = (x,¬g x)) (fresh L) (by
    rintro w (hw | rfl)
    · exact ⟨_,.inl ⟨w,hw,rfl⟩,by rintro x _ rfl; exact Iff.rfl⟩
    · exact ⟨_,.inr rfl,by rintro x _ rfl; exact Iff.rfl⟩)
  have e : maj (liftW g) Prod.snd (liftW f) = maj (liftW g) Prod.snd h := by
    funext ⟨x,y⟩
    have good := eq x (x,¬g x) rfl
    by_cases hy : y = ¬g x
    · subst y
      simp only [maj,op,liftW,good]
    · have same : y = g x := by
        apply propext
        by_cases a : y <;> by_cases b : g x <;> simp [a,b] at hy ⊢
      subst y
      by_cases b : g x <;> simp [maj,op,liftW,b]
  rw [e]
  exact finish dh (.inl ⟨g,hg,rfl⟩) (.inr rfl)

theorem restore {g : Wire X} (hg : L g)
    (D : Dag (fresh L) s q p (maj (liftW g) Prod.snd (liftW f))) :
    Dag L (s+1) (q+1) (p+1) f := by
  obtain ⟨h,dh,eq⟩ := retag D (fun y x => y = (x,¬g x)) (add L (inv g)) (by
    rintro w (⟨v,hv,rfl⟩ | rfl)
    · exact ⟨v,.inl hv,by rintro _ x rfl; exact Iff.rfl⟩
    · exact ⟨_,.inr rfl,by rintro _ x rfl; exact Iff.rfl⟩)
  have e : f = h := by
    funext x
    apply propext
    have good := eq (x,¬g x) x rfl
    by_cases b : g x <;> simpa [maj,op,liftW,b] using good
  rw [e]
  exact .neg hg dh

def Space (X : Type) : Nat → Type
| 0 => X
| k+1 => Space (X × Prop) k

def widen : {X : Type} → (k : Nat) → Stock X → Stock (Space X k)
| _, 0, L => L
| _, k+1, L => widen k (fresh L)

def order : {X : Type} → (k : Nat) → OrdRel X → OrdRel (Space X k)
| _, 0, r => r
| _, k+1, r => order k (prodR r)

def pull : {X : Type} → (k : Nat) → Wire X → Wire (Space X k)
| _, 0, w => w
| _, k+1, w => pull k (liftW w)

theorem widened (k : Nat) {a : Wire X} (ha : L a) : widen k L (pull k a) := by
  induction k generalizing X with
  | zero => exact ha
  | succ k ih => exact ih (L := fresh L) (a := liftW a) (.inl ⟨_,ha,rfl⟩)

theorem splitStock (k : Nat) {a b : Wire X} (c : Bool) :
    widen k (add L (op c a b)) = add (widen k L) (op c (pull k a) (pull k b)) := by
  induction k generalizing X with
  | zero => rfl
  | succ k ih =>
    have e : fresh (add L (op c a b)) = add (fresh L) (op c (liftW a) (liftW b)) := by
      funext v
      apply propext
      constructor
      · rintro (⟨w,(hw | rfl),rfl⟩ | rfl)
        · exact .inl (.inl ⟨_,hw,rfl⟩)
        · exact .inr rfl
        · exact .inl (.inr rfl)
      · rintro ((⟨w,hw,rfl⟩ | rfl) | rfl)
        · exact .inl ⟨_,.inl hw,rfl⟩
        · exact .inr rfl
        · exact .inl ⟨_,.inr rfl,rfl⟩
    rw [widen,e]
    exact ih

theorem majInc {r : OrdRel X} {g : Wire X} (hg : inc r g) (hf : inc r f) :
    inc (prodR r) (maj (liftW g) Prod.snd (liftW f)) := by
  intro x y hxy
  simp only [maj,op,liftW, Bool.false_eq_true, ↓reduceIte]
  have eg := hg _ _ hxy.1
  have ef := hf _ _ hxy.1
  have ey := hxy.2
  rintro (⟨a,b⟩ | ⟨ab,v⟩)
  · exact .inl ⟨eg a,ey b⟩
  · exact .inr ⟨ab.imp eg ey,ef v⟩

/-- Pay for the original prefix once. The new answer must withstand arbitrary
    redesign on all k extra inputs. No limit on use of those inputs is imposed. -/
theorem extract (r : OrdRel X) (hL : ∀ w, L w → inc r w) (hf : inc r f)
    (D : Dag L s q p f) (k : Nat) (hk : k ≤ q) :
    ∃ F pF, inc (order k r) F ∧ Dag (widen k L) (s+3*k) (q-k) pF F ∧
      ∀ t b z, Dag (widen k L) t b z F →
      ∃ u z', u ≤ p+t ∧ Dag L u (b+k) z' f := by
  induction k generalizing X s q p with
  | zero => exact ⟨f,p,hf,D,fun t _ z d => ⟨t,z,by omega,d⟩⟩
  | succ k prev =>
    induction D with
    | out => omega
    | @bin L a b s q p f c ha hb tail ih =>
      have ok : ∀ w, add L (op c a b) w → inc r w := by
        rintro w (hw | rfl)
        · exact hL _ hw
        intro x y hxy
        have ea := hL _ ha _ _ hxy
        have eb := hL _ hb _ _ hxy
        cases c
        · exact fun v => Or.imp ea eb v
        · exact fun v => And.intro (ea v.1) (eb v.2)
      obtain ⟨F,pF,mon,src,back⟩ := ih ok hf hk
      rw [splitStock] at src back
      rw [if_neg (show q ≠ 0 by omega)]
      refine ⟨F,(if q-(k+1) = 0 then pF else pF+1),mon,?_,?_⟩
      · rw [show s+1+3*(k+1) = s+3*(k+1)+1 by omega]
        exact .bin c (widened _ ha) (widened _ hb) src
      · intro t d z target
        obtain ⟨v,dv,ev⟩ := retag target (· = ·)
          (add (widen (k+1) L) (op c (pull (k+1) a) (pull (k+1) b))) (by
            intro w hw
            exact ⟨w,.inl hw,by rintro x _ rfl; exact Iff.rfl⟩)
        have e : F = v := funext fun x => propext (ev x x rfl)
        rw [← e] at dv
        obtain ⟨u,w,hu,du⟩ := back t d z dv
        exact ⟨u+1,_,by omega,.bin c ha hb du⟩
    | @neg L g s q p f hg tail _ =>
      have ok : ∀ w, fresh L w → inc (prodR r) w := by
        rintro w (⟨v,hv,rfl⟩ | rfl)
        · exact fun _ _ e => hL _ hv _ _ e.1
        · exact fun _ _ e => e.2
      obtain ⟨F,pF,mon,src,back⟩ := prev (prodR r) ok
        (majInc (hL _ hg) hf) (first hg tail) (by omega)
      refine ⟨F,pF,mon,?_,?_⟩
      · rw [show s+1+3*(k+1) = s+4+3*k by omega, Nat.succ_sub_succ_eq_sub]
        exact src
      · intro t d z target
        obtain ⟨u,w,hu,du⟩ := back t d z target
        exact ⟨u+1,_,by omega,restore hg du⟩

theorem cost (D : Dag L s q p f) : q ≤ p ∧ p ≤ s := by
  induction D with
  | out => omega
  | bin _ _ _ _ ih => split <;> omega
  | neg _ _ ih => omega

theorem last (r : OrdRel X) (hL : ∀ w, L w → inc r w) (hf : inc r f)
    (D : Dag L s (q+1) p f) :
    ∃ F pF, inc (order q r) F ∧ Dag (widen q L) (s+3*q) 1 pF F ∧
      ∀ t z, Dag (widen q L) t 0 z F → ∃ u z', u ≤ s+t ∧ Dag L u q z' f := by
  obtain ⟨F,pF,m,src,back⟩ := extract r hL hf D q (by omega)
  rw [show q+1-q = 1 by omega] at src
  refine ⟨F,pF,m,src,?_⟩
  intro t z target
  obtain ⟨u,w,hu,du⟩ := back t 0 z target
  rw [Nat.zero_add] at du
  have := cost D
  exact ⟨u,w,by omega,du⟩

#print axioms first
#print axioms restore
#print axioms extract
#print axioms last

end Adjacent
